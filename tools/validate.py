#!/usr/bin/env python3
"""Validate canonical agents/, skills/, commands/ trees against house rules.

Stdlib only. Parses the small YAML subset this library emits and rejects
anything outside it rather than guessing. Exit 0 (silent) when valid;
exit 1 with `path: rule: message` lines otherwise.

Usage: python3 tools/validate.py [root]   (root defaults to this repo)
"""
import re
import sys
from pathlib import Path

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# provider/model(#variant)? — model ids may themselves contain "/"
# (e.g. openrouter/openrouter/free) and a ":free"-style suffix.
MODEL = re.compile(r"^[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)+(?::[A-Za-z0-9._-]+)?(#[A-Za-z0-9._-]+)?$")
COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
PLACEHOLDER = re.compile(r"^(CHANGE_ME|your[-_.].*|example.*|placeholder.*)$", re.I)

SECRET_PATTERNS = [
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("sk-token", re.compile(r"\bsk-[A-Za-z0-9_-]{8,}")),
    ("gh-token", re.compile(r"\bgh[posur]_[A-Za-z0-9]{8,}")),
    ("assignment-secret", re.compile(
        r"(?i)\b(password|api[_-]?key|secret|token)\s*[:=]\s*\"?([A-Za-z0-9_\-./+]{8,})")),
]

AGENT_KEYS = {"description", "mode", "model", "color", "steps", "hidden", "permissions"}
SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata",
              "allowed-tools", "disable-model-invocation"}
COMMAND_KEYS = {"description", "agent", "model", "subagent"}
MODES = {"primary", "subagent", "all"}
EFFECTS = {"allow", "ask", "deny"}
# skills may also be a flat <source>/<id>.md file; directory form is canonical.

errors = []


def err(path, rule, message):
    errors.append(f"{path}: {rule}: {message}")


def scalar(raw):
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    return raw


def parse_frontmatter(text, path):
    """Return (fields, body) or (None, body) after recording errors."""
    if "\t" in text.split("---", 2)[1] if text.count("---") >= 2 else False:
        err(path, "frontmatter", "tabs are not allowed in frontmatter")
    if not text.startswith("---\n"):
        err(path, "frontmatter", "file must start with '---'")
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        err(path, "frontmatter", "frontmatter is not closed with '---'")
        return None, text
    block, body = text[4:end], text[end + 5:]
    fields, current = {}, None
    perms, meta = [], {}
    for lineno, line in enumerate(block.splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        stripped = line.strip()
        if line[:1] not in (" ", "-"):
            m = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):(?:\s+(.*))?$", line)
            if not m:
                err(path, "frontmatter", f"line {lineno}: cannot parse {line!r}")
                current = None
                continue
            key, value = m.group(1), (m.group(2) or "").strip()
            if key in fields:
                err(path, "frontmatter", f"line {lineno}: duplicate key {key!r}")
            current = key
            if key == "permissions":
                fields[key] = perms
            elif key == "metadata":
                fields[key] = meta
            else:
                fields[key] = scalar(value)
            continue
        # indented / list lines belong to the current key
        if current == "permissions":
            if stripped.startswith("- "):
                item = {}
                perms.append(item)
                kv = stripped[2:]
                m = re.match(r"^([A-Za-z]+):\s+(.*)$", kv)
                if m:
                    item[m.group(1)] = scalar(m.group(2))
                continue
            m = re.match(r"^([A-Za-z]+):\s+(.*)$", stripped)
            if m and perms:
                perms[-1][m.group(1)] = scalar(m.group(2))
            else:
                err(path, "frontmatter", f"line {lineno}: bad permissions entry {line!r}")
        elif current == "metadata":
            m = re.match(r"^([A-Za-z0-9_./-]+):\s+(.*)$", stripped)
            if m:
                meta[m.group(1)] = scalar(m.group(2))
            else:
                err(path, "frontmatter", f"line {lineno}: bad metadata entry {line!r}")
        else:
            err(path, "frontmatter",
                f"line {lineno}: indented line under {current!r} is outside the supported subset")
    return fields, body


def scan_secrets(text, path):
    for rule, pattern in SECRET_PATTERNS:
        for hit in pattern.finditer(text):
            value = hit.group(2) if hit.lastindex else hit.group(0)
            if value and PLACEHOLDER.match(value):
                continue
            if rule == "assignment-secret" and value and PLACEHOLDER.match(value):
                continue
            err(path, rule, "secret-shaped string found")
            break


def check_whitelist(fields, allowed, path):
    for key in fields:
        if key not in allowed:
            err(path, "frontmatter",
                f"key {key!r} is outside the supported subset (allowed: {', '.join(sorted(allowed))})")


def check_model(value, path):
    if value and not MODEL.match(value):
        err(path, "model", f"{value!r} is not provider/model(#variant)? format")


def catalog_has(catalog_text, item_id, path):
    if catalog_text is None:
        err(path, "catalog", "CATALOG.md missing at repo root")
    elif f"`{item_id}`" not in catalog_text:
        err(path, "catalog", f"no CATALOG.md entry for id {item_id!r}")


def validate_agent(path, root, catalog):
    item_id = path.stem
    rel = path.relative_to(root)
    if not KEBAB.match(item_id) or len(item_id) > 64:
        err(rel, "id", f"agent id {item_id!r} must be kebab-case, ≤64 chars")
    text = path.read_text(errors="ignore")
    fields, _body = parse_frontmatter(text, rel)
    if fields is None:
        return
    check_whitelist(fields, AGENT_KEYS, rel)
    if not fields.get("description"):
        err(rel, "description", "agent needs a description")
    if fields.get("mode", "primary") not in MODES:
        err(rel, "mode", f"{fields.get('mode')!r} not one of {sorted(MODES)}")
    check_model(fields.get("model", ""), rel)
    if fields.get("color") and not COLOR.match(fields["color"]):
        err(rel, "color", "color must be #rrggbb")
    if "steps" in fields and not (fields["steps"].isdigit() and int(fields["steps"]) > 0):
        err(rel, "steps", "steps must be a positive integer")
    perms = fields.get("permissions")
    if not isinstance(perms, list) or not perms:
        err(rel, "permissions", "agents must declare a non-empty permissions list")
        perms = []
    for rule in perms:
        if set(rule) != {"action", "resource", "effect"}:
            err(rel, "permissions", f"rule must have exactly action/resource/effect: {rule}")
        elif rule["effect"] not in EFFECTS:
            err(rel, "permissions", f"bad effect in rule {rule}")
    # read-only agents (edit denied) must also deny .env access via
    # read, grep, and glob alike: grep returns file contents, so a
    # read-only deny alone does not close the credential path.
    edit_denied = any(r.get("action") == "edit" and r.get("effect") == "deny" for r in perms)
    if edit_denied:
        for act in ("read", "grep", "glob"):
            env_denied = {r.get("resource") for r in perms
                          if r.get("action") == act and r.get("effect") == "deny"}
            for needed in ("*.env", "*.env.*"):
                if needed not in env_denied:
                    err(rel, "permissions",
                        f"read-only agent must deny reading {needed} via {act} (action {act}, effect deny)")
    scan_secrets(text, rel)
    catalog_has(catalog, item_id, rel)


def validate_skill(path, root, catalog):
    if path.name == "SKILL.md":
        item_id = path.parent.name
    else:
        item_id = path.stem
    rel = path.relative_to(root)
    if not KEBAB.match(item_id) or len(item_id) > 64:
        err(rel, "id", f"skill id {item_id!r} must be kebab-case, ≤64 chars")
    text = path.read_text(errors="ignore")
    fields, _body = parse_frontmatter(text, rel)
    if fields is None:
        return
    check_whitelist(fields, SKILL_KEYS, rel)
    if fields.get("name") and fields["name"] != item_id:
        err(rel, "name", f"skill name {fields['name']!r} must match directory/id {item_id!r}")
    desc = fields.get("description", "")
    if not desc:
        err(rel, "description", "skill needs a description (agents only see described skills)")
    elif len(desc) > 1024:
        err(rel, "description", f"description is {len(desc)} chars, max 1024")
    scan_secrets(text, rel)
    catalog_has(catalog, item_id, rel)


def validate_command(path, root, catalog):
    item_id = path.stem
    rel = path.relative_to(root)
    if not KEBAB.match(item_id) or len(item_id) > 64:
        err(rel, "id", f"command id {item_id!r} must be kebab-case, ≤64 chars")
    text = path.read_text(errors="ignore")
    fields, body = parse_frontmatter(text, rel)
    if fields is None:
        return
    check_whitelist(fields, COMMAND_KEYS, rel)
    if "subtask" in fields:
        err(rel, "frontmatter", "subtask is deprecated; use subagent")
    check_model(fields.get("model", ""), rel)
    if not body.strip():
        err(rel, "body", "command body (the prompt template) is empty")
    scan_secrets(text, rel)
    catalog_has(catalog, item_id, rel)


def main(argv):
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    catalog_path = root / "CATALOG.md"
    catalog = catalog_path.read_text(errors="ignore") if catalog_path.exists() else None

    agents_dir = root / "agents"
    if agents_dir.is_dir():
        for path in sorted(agents_dir.glob("*.md")):
            validate_agent(path, root, catalog)

    skills_dir = root / "skills"
    if skills_dir.is_dir():
        for path in sorted(skills_dir.glob("*.md")):
            validate_skill(path, root, catalog)
        for path in sorted(skills_dir.rglob("SKILL.md")):
            validate_skill(path, root, catalog)

    commands_dir = root / "commands"
    if commands_dir.is_dir():
        for path in sorted(commands_dir.glob("*.md")):
            validate_command(path, root, catalog)

    # Secret-shape scan beyond the structured trees: root docs and
    # skill support files (references, licences) are part of what a
    # public flip would publish, so they are scanned too. Hostname /
    # internal-path scanning is deliberately not done here — that is
    # the public-flip gate's job (security-reviewer, Task 6.3).
    for path in sorted(root.glob("*.md")):
        scan_secrets(path.read_text(errors="ignore"), path.relative_to(root))
    if skills_dir.is_dir():
        for path in sorted(skills_dir.rglob("*")):
            if path.is_file() and path.name != "SKILL.md":
                scan_secrets(path.read_text(errors="ignore"), path.relative_to(root))

    if errors:
        print("\n".join(sorted(errors)))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

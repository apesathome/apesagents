#!/usr/bin/env python3
"""Install a profile selection from this library into a target config dir.

Usage:
  sync.py <profile> <target-dir> [--apply] [--root DIR]

Dry-run is the default: it prints one line per file
(`copy|overwrite|unchanged <dest>`) and writes nothing. With --apply it
copies, backs up differing files to `<file>.bak-<date>`, and writes
`<target>/.config-library-manifest` listing exactly what it installed
(rollback: delete those files, restore the .bak files).

Preflight is all-or-nothing: unknown kinds, malformed lines, or missing
sources abort before anything is written. The target is always the
explicit argument; it is never inferred.
"""
import shutil
import sys
from datetime import date
from pathlib import Path

KINDS = {"agent", "skill", "command"}


def parse_profile(text, profile_path):
    """Return (entries, errors); entries are (kind, id) in file order, deduped."""
    entries, errors, seen = [], [], set()
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"{profile_path}:{lineno}: malformed line (expected kind:id): {raw!r}")
            continue
        kind, item_id = (part.strip() for part in line.split(":", 1))
        if kind not in KINDS:
            errors.append(f"{profile_path}:{lineno}: unknown kind {kind!r} (expected {sorted(KINDS)})")
            continue
        if not item_id or "/" in item_id or "\\" in item_id:
            errors.append(f"{profile_path}:{lineno}: bad id {item_id!r}")
            continue
        if (kind, item_id) not in seen:
            seen.add((kind, item_id))
            entries.append((kind, item_id))
    return entries, errors


def source_files(root, kind, item_id):
    """Return [(source_path, dest_relpath)] or None when the source is missing."""
    if kind == "agent":
        src = root / "agents" / f"{item_id}.md"
        return [(src, Path("agents") / src.name)] if src.is_file() and not src.is_symlink() else None
    if kind == "command":
        src = root / "commands" / f"{item_id}.md"
        return [(src, Path("commands") / src.name)] if src.is_file() and not src.is_symlink() else None
    # skill: directory form preferred, flat .md also supported
    skill_dir = root / "skills" / item_id
    if skill_dir.is_dir() and (skill_dir / "SKILL.md").is_file():
        # Only regular, non-hidden .md/.txt files install: a stray
        # script, credential file, or symlink inside a skill dir must
        # never be copied into a target config by --apply.
        return [(p, Path("skills") / item_id / p.relative_to(skill_dir))
                for p in sorted(skill_dir.rglob("*"))
                if p.is_file() and not p.is_symlink()
                and not p.name.startswith(".") and p.suffix in (".md", ".txt")]
    flat = root / "skills" / f"{item_id}.md"
    if flat.is_file() and not flat.is_symlink():
        return [(flat, Path("skills") / flat.name)]
    return None


def backup_name(dest):
    stamp = date.today().isoformat()
    candidate = dest.with_name(f"{dest.name}.bak-{stamp}")
    counter = 1
    while candidate.exists():
        counter += 1
        candidate = dest.with_name(f"{dest.name}.bak-{stamp}-{counter}")
    return candidate


def main(argv):
    args, apply_flag = [], False
    root = Path(__file__).resolve().parent.parent
    it = iter(range(1, len(argv)))
    for i in it:
        arg = argv[i]
        if arg == "--apply":
            apply_flag = True
        elif arg == "--root":
            root = Path(argv[next(it)]).resolve()
        elif arg.startswith("--"):
            print(f"unknown flag {arg}\nusage: sync.py <profile> <target-dir> [--apply] [--root DIR]")
            return 2
        else:
            args.append(arg)
    apply = apply_flag
    if len(args) != 2:
        print("usage: sync.py <profile> <target-dir> [--apply] [--root DIR]")
        return 2
    profile_path, target = Path(args[0]).resolve(), Path(args[1]).resolve()

    if not profile_path.is_file():
        print(f"missing-source profile {profile_path}")
        return 1
    entries, errors = parse_profile(profile_path.read_text(), profile_path)

    plan = []  # (action, src, dest_rel, dest)
    for kind, item_id in entries:
        found = source_files(root, kind, item_id)
        if found is None:
            errors.append(f"missing-source {kind}:{item_id}")
            continue
        for src, rel in found:
            dest = target / rel
            if dest.is_file() and dest.read_bytes() == src.read_bytes():
                action = "unchanged"
            elif dest.exists():
                action = "overwrite"
            else:
                action = "copy"
            plan.append((action, src, rel, dest))

    for action, _src, rel, _dest in plan:
        print(f"{action} {rel}")
    for err in errors:
        print(err)
    if errors:
        return 1
    if not apply:
        return 0

    installed = []
    for action, src, rel, dest in plan:
        if action == "overwrite":
            shutil.copyfile(dest, backup_name(dest))
        if action != "unchanged":
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dest)
        installed.append(str(rel))
    target.mkdir(parents=True, exist_ok=True)
    (target / ".config-library-manifest").write_text("\n".join(sorted(installed)) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

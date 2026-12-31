"""Validator tests: one valid tree, plus one violation per rule (Task 3.1)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parent.parent / "tools" / "validate.py"

GOOD_AGENT = """---
description: Reviews changes for correctness
mode: subagent
permissions:
  - action: "*"
    resource: "*"
    effect: deny
  - action: read
    resource: "*"
    effect: allow
  - action: read
    resource: "*.env"
    effect: deny
  - action: read
    resource: "*.env.*"
    effect: deny
  - action: grep
    resource: "*.env"
    effect: deny
  - action: grep
    resource: "*.env.*"
    effect: deny
  - action: glob
    resource: "*.env"
    effect: deny
  - action: glob
    resource: "*.env.*"
    effect: deny
  - action: edit
    resource: "*"
    effect: deny
---

Review the change. Report findings by severity.
"""

GOOD_SKILL = """---
name: good-skill
description: Does a useful thing when asked
---

Follow these steps.
"""

GOOD_COMMAND = """---
description: Review a path
agent: reviewer
---

Review $ARGUMENTS.
"""


def make_tree(files):
    """files: dict relative-path -> text. Returns (tmpdir, root)."""
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    (root / "CATALOG.md").write_text(
        "# Catalog\n\n`good-agent` `good-skill` `good-cmd`\n")
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return tmp, root


def run(root):
    return subprocess.run([sys.executable, str(VALIDATOR), str(root)],
                          capture_output=True, text=True)


def valid_tree(**overrides):
    files = {
        "agents/good-agent.md": GOOD_AGENT,
        "skills/good-skill/SKILL.md": GOOD_SKILL,
        "commands/good-cmd.md": GOOD_COMMAND,
    }
    files.update(overrides)
    return make_tree(files)


class ValidateGoodTree(unittest.TestCase):
    def test_valid_tree_passes_silently(self):
        tmp, root = valid_tree()
        with tmp:
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(result.stdout, "")

    def test_model_with_slash_and_free_suffix_passes(self):
        # Model ids may contain "/" (openrouter/openrouter/free).
        good = GOOD_AGENT.replace("mode: subagent", "mode: subagent\nmodel: openrouter/openrouter/free")
        tmp, root = valid_tree(**{"agents/good-agent.md": good})
        with tmp:
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual(result.stdout, "")

    def test_empty_tree_passes(self):
        tmp, root = make_tree({})
        with tmp:
            self.assertEqual(run(root).returncode, 0)

    def test_placeholder_secret_is_allowed(self):
        tmp, root = valid_tree(**{
            "agents/good-agent.md": GOOD_AGENT.replace(
                "Review the change.", "Set password=CHANGE_ME first.")})
        with tmp:
            self.assertEqual(run(root).returncode, 0)


class ValidateViolations(unittest.TestCase):
    def assert_rule(self, files, needle):
        tmp, root = make_tree(files)
        with tmp:
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn(needle, result.stdout)

    def base(self, **overrides):
        files = {
            "agents/good-agent.md": GOOD_AGENT,
            "skills/good-skill/SKILL.md": GOOD_SKILL,
            "commands/good-cmd.md": GOOD_COMMAND,
        }
        files.update(overrides)
        return files

    def test_bad_agent_id(self):
        self.assert_rule(self.base(**{"agents/Bad_Agent.md": GOOD_AGENT}), ": id:")

    def test_missing_description(self):
        bad = GOOD_AGENT.replace("description: Reviews changes for correctness\n", "")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": description:")

    def test_invalid_mode(self):
        bad = GOOD_AGENT.replace("mode: subagent", "mode: boss")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": mode:")

    def test_invalid_model(self):
        bad = GOOD_AGENT.replace("mode: subagent", "mode: subagent\nmodel: opus")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": model:")

    def test_readonly_agent_without_env_deny(self):
        bad = GOOD_AGENT.replace("""  - action: read
    resource: "*.env"
    effect: deny
  - action: read
    resource: "*.env.*"
    effect: deny
""", "")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), "must deny reading *.env")

    def test_unknown_frontmatter_key_rejected(self):
        bad = GOOD_AGENT.replace("mode: subagent", "mode: subagent\ntemperature: 0.1")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), "temperature")

    def test_unclosed_frontmatter(self):
        bad = GOOD_AGENT.replace("---\n\nReview", "Review")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": frontmatter:")

    def test_private_key_rejected(self):
        # Built by concatenation so no scanner-shaped literal sits in this repo.
        bad = GOOD_AGENT + "\n-----BEGIN " + "RSA PRIVATE KEY-----\n"
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": private-key:")

    def test_sk_token_rejected(self):
        bad = GOOD_AGENT.replace("Review the change.", "key sk-" + "abcdefgh12345678 here")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), ": sk-token:")

    def test_readonly_agent_without_grep_env_deny(self):
        bad = GOOD_AGENT.replace("""  - action: grep
    resource: "*.env"
    effect: deny
  - action: grep
    resource: "*.env.*"
    effect: deny
""", "")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), "must deny reading *.env via grep")

    def test_readonly_agent_without_glob_env_deny(self):
        bad = GOOD_AGENT.replace("""  - action: glob
    resource: "*.env"
    effect: deny
  - action: glob
    resource: "*.env.*"
    effect: deny
""", "")
        self.assert_rule(self.base(**{"agents/good-agent.md": bad}), "must deny reading *.env via glob")

    def test_root_doc_secret_scanned(self):
        files = self.base(**{"NOTES.md": "leaked key sk-" + "abcdefgh12345678\n"})
        self.assert_rule(files, "NOTES.md: sk-token:")

    def test_skill_support_secret_scanned(self):
        files = self.base(**{"skills/good-skill/references/notes.md":
                             "leaked key sk-" + "abcdefgh12345678\n"})
        self.assert_rule(files, "skills/good-skill/references/notes.md: sk-token:")

    def test_missing_catalog_entry(self):
        files = self.base(**{"agents/other-agent.md": GOOD_AGENT})
        # other-agent.md is a second file; good-agent stays valid
        self.assert_rule(files, "no CATALOG.md entry for id 'other-agent'")

    def test_skill_name_mismatch(self):
        bad = GOOD_SKILL.replace("name: good-skill", "name: other-name")
        self.assert_rule(self.base(**{"skills/good-skill/SKILL.md": bad}), ": name:")

    def test_skill_description_too_long(self):
        bad = GOOD_SKILL.replace("Does a useful thing when asked", "x" * 1025)
        self.assert_rule(self.base(**{"skills/good-skill/SKILL.md": bad}), ": description:")

    def test_empty_command_body(self):
        bad = "---\ndescription: Review a path\n---\n"
        self.assert_rule(self.base(**{"commands/good-cmd.md": bad}), ": body:")

    def test_deprecated_subtask_rejected(self):
        bad = GOOD_COMMAND.replace("agent: reviewer", "agent: reviewer\nsubtask: true")
        self.assert_rule(self.base(**{"commands/good-cmd.md": bad}), "subtask")


if __name__ == "__main__":
    unittest.main()

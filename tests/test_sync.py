"""Sync tool tests (Task 3.2): dry-run writes nothing; apply is exact and reversible."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SYNC = Path(__file__).resolve().parent.parent / "tools" / "sync.py"

AGENT = "---\ndescription: Good agent\nmode: subagent\n---\nBody.\n"
SKILL = "---\nname: good-skill\ndescription: Does a thing\n---\nSteps.\n"
REF = "reference material\n"
COMMAND = "---\ndescription: Do it\n---\nDo $ARGUMENTS.\n"


def make_tree(profile_text):
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name) / "library"
    target = Path(tmp.name) / "target"
    files = {
        "agents/good-agent.md": AGENT,
        "skills/good-skill/SKILL.md": SKILL,
        "skills/good-skill/references/r.md": REF,
        "commands/good-cmd.md": COMMAND,
        "profiles/test.txt": profile_text,
    }
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    target.mkdir()
    return tmp, root, target


def sync(root, profile, target, *extra):
    return subprocess.run(
        [sys.executable, str(SYNC), str(profile), str(target), "--root", str(root), *extra],
        capture_output=True, text=True)


PROFILE = "agent:good-agent\nskill:good-skill\ncommand:good-cmd\n"


class SyncDryRun(unittest.TestCase):
    def test_dry_run_reports_and_writes_nothing(self):
        tmp, root, target = make_tree(PROFILE)
        with tmp:
            result = sync(root, root / "profiles/test.txt", target)
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("copy agents/good-agent.md", result.stdout)
            self.assertIn("copy skills/good-skill/references/r.md", result.stdout)
            self.assertEqual(list(target.iterdir()), [])

    def test_missing_source_aborts_without_writing(self):
        tmp, root, target = make_tree("agent:nope\n")
        with tmp:
            keep = target / "keep.txt"
            keep.write_text("keep me\n")
            result = sync(root, root / "profiles/test.txt", target, "--apply")
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing-source agent:nope", result.stdout)
            self.assertEqual([p.name for p in target.iterdir()], ["keep.txt"])
            self.assertEqual(keep.read_text(), "keep me\n")

    def test_symlinked_sources_are_missing_sources(self):
        cases = [
            ("agent", "good-agent", "agents/good-agent.md", "agent:good-agent\n"),
            ("command", "good-cmd", "commands/good-cmd.md", "command:good-cmd\n"),
            ("skill", "flat-skill", "skills/flat-skill.md", "skill:flat-skill\n"),
        ]
        for kind, item_id, rel, profile in cases:
            with self.subTest(kind=kind):
                tmp, root, target = make_tree(profile)
                with tmp:
                    outside = Path(tmp.name) / "outside.md"
                    outside.write_text("outside\n")
                    link = root / rel
                    link.parent.mkdir(parents=True, exist_ok=True)
                    if link.exists() or link.is_symlink():
                        link.unlink()
                    link.symlink_to(outside)
                    keep = target / "keep.txt"
                    keep.write_text("keep me\n")
                    result = sync(root, root / "profiles/test.txt", target, "--apply")
                    self.assertEqual(result.returncode, 1, result.stdout)
                    self.assertIn(f"missing-source {kind}:{item_id}", result.stdout)
                    self.assertEqual([p.name for p in target.iterdir()], ["keep.txt"])
                    self.assertEqual(keep.read_text(), "keep me\n")

    def test_unknown_kind_is_an_error(self):
        tmp, root, target = make_tree("bogus:thing\n")
        with tmp:
            result = sync(root, root / "profiles/test.txt", target)
            self.assertEqual(result.returncode, 1)
            self.assertIn("unknown kind", result.stdout)


class SyncApply(unittest.TestCase):
    def test_apply_installs_exactly_the_profile(self):
        tmp, root, target = make_tree(PROFILE)
        with tmp:
            result = sync(root, root / "profiles/test.txt", target, "--apply")
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertEqual((target / "agents/good-agent.md").read_text(), AGENT)
            self.assertEqual((target / "skills/good-skill/references/r.md").read_text(), REF)
            self.assertEqual((target / "commands/good-cmd.md").read_text(), COMMAND)
            manifest = (target / ".config-library-manifest").read_text().splitlines()
            self.assertEqual(sorted(manifest), sorted([
                "agents/good-agent.md", "commands/good-cmd.md",
                "skills/good-skill/SKILL.md", "skills/good-skill/references/r.md"]))

    def test_apply_skips_scripts_and_dotfiles_in_skill_dir(self):
        tmp, root, target = make_tree("skill:good-skill\n")
        with tmp:
            skill_dir = root / "skills/good-skill"
            (skill_dir / "run.sh").write_text("#!/bin/sh\necho hi\n")
            (skill_dir / ".env").write_text("SECRET=do-not-copy\n")
            (skill_dir / "notes.txt").write_text("plain notes\n")
            result = sync(root, root / "profiles/test.txt", target, "--apply")
            self.assertEqual(result.returncode, 0, result.stdout)
            installed = target / "skills/good-skill"
            self.assertTrue((installed / "SKILL.md").is_file())
            self.assertTrue((installed / "notes.txt").is_file())
            self.assertFalse((installed / "run.sh").exists())
            self.assertFalse((installed / ".env").exists())
            manifest = (target / ".config-library-manifest").read_text()
            self.assertNotIn("run.sh", manifest)
            self.assertNotIn(".env", manifest)

    def test_second_apply_is_unchanged(self):
        tmp, root, target = make_tree(PROFILE)
        with tmp:
            sync(root, root / "profiles/test.txt", target, "--apply")
            result = sync(root, root / "profiles/test.txt", target, "--apply")
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("unchanged agents/good-agent.md", result.stdout)

    def test_overwrite_backs_up_and_rollback_restores(self):
        tmp, root, target = make_tree(PROFILE)
        with tmp:
            sync(root, root / "profiles/test.txt", target, "--apply")
            dest = target / "agents/good-agent.md"
            dest.write_text("locally edited\n")
            result = sync(root, root / "profiles/test.txt", target, "--apply")
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("overwrite agents/good-agent.md", result.stdout)
            backups = list(dest.parent.glob("good-agent.md.bak-*"))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(), "locally edited\n")
            self.assertEqual(dest.read_text(), AGENT)
            # rollback: delete manifest files, restore backups
            for rel in (target / ".config-library-manifest").read_text().splitlines():
                (target / rel).unlink()
            backups[0].rename(dest)
            self.assertEqual(dest.read_text(), "locally edited\n")


if __name__ == "__main__":
    unittest.main()

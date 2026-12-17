import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from install import DEST, SOURCE, inventory, select


class InstallerTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="rust project ")
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name)
        self.root = self.project / ".agents/skills"

    def run_cli(self, *args, fails=False):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("install.py")),
             "--project", str(self.project), *args],
            text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode != 0, fails, result.stderr)
        return result.stdout

    def test_all_and_repeat(self):
        args = ["--profile", "all"]
        for agent in DEST:
            args.extend(["--agent", agent])
        self.run_cli(*args)
        for root in (self.root, self.project / ".claude/skills"):
            self.assertEqual(inventory(root), inventory(SOURCE))
        self.assertEqual(self.run_cli(*args).count("Unchanged"), 2 * len(select("all", [])))

    def test_profiles(self):
        for profile in ["core", "backend", "systems"]:
            self.run_cli("--agent", "claude", "--profile", profile, "--skill", "rust-wasm")
            for name in select(profile, ["rust-wasm"]):
                self.assertTrue((self.project / ".claude/skills" / name / "SKILL.md").is_file())

    def test_no_write(self):
        self.run_cli("--agent", "codex", "--profile", "all", "--dry-run")
        self.run_cli("--agent", "codex", "--skill", "../escape", fails=True)
        self.run_cli("--agent", "codex", fails=True)
        self.assertFalse(list(self.project.iterdir()))

    def test_conflict_before_copy(self):
        changed = self.root / "rust-wasm/SKILL.md"
        changed.parent.mkdir(parents=True)
        changed.write_text("mine")
        self.run_cli("--agent", "antigravity", "--profile", "all", fails=True)
        self.assertEqual(changed.read_text(), "mine")
        self.assertEqual(list(self.root.iterdir()), [changed.parent])

    def test_markdown_checkout_line_endings(self):
        args = ["--agent", "codex", "--skill", "rust-ownership"]
        self.run_cli(*args)
        for path in self.root.rglob("*.md"):
            crlf = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
            path.write_bytes(crlf)
            self.assertIn("Unchanged", self.run_cli(*args))
            self.assertEqual(path.read_bytes(), crlf)
        changed = self.root / "rust-ownership/references/decision.md"
        data = changed.read_bytes() + b"local edit\r\n"
        changed.write_bytes(data)
        self.run_cli(*args, fails=True)
        self.assertEqual(changed.read_bytes(), data)

    def test_other_bytes_remain_significant(self):
        for value in (b"extra space ", b"lone\r", b"\r\n"):
            file = self.project / "other.bin"
            file.write_bytes(value)
            self.assertEqual(inventory(self.project)[Path("other.bin")], value)

    def test_agent_profile_matrix(self):
        for agent, destination in DEST.items():
            for profile, count in [("core", 9), ("systems", 15), ("backend", 17), ("all", 38)]:
                with self.subTest(agent=agent, profile=profile):
                    original = self.project
                    self.project = original / (agent + "-" + profile)
                    self.project.mkdir()
                    try:
                        args = ["--agent", agent, "--profile", profile]
                        self.run_cli(*args)
                        root = self.project / destination / "skills"
                        self.assertEqual(len(list(root.iterdir())), count)
                        self.assertEqual(self.run_cli(*args).count("Unchanged"), count)
                    finally:
                        self.project = original

    def test_link(self):
        outside = self.project / "outside"
        outside.mkdir()
        try:
            (self.project / ".agents").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.run_cli("--agent", "codex", "--profile", "core", fails=True)
        self.assertFalse(list(outside.iterdir()))


if __name__ == "__main__":
    unittest.main()

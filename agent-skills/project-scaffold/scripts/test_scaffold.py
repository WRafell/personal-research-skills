"""Verify scaffold generation and protection of existing project files."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("scaffold.py")


class ScaffoldTests(unittest.TestCase):
    def run_scaffold(
        self, destination: Path, environment: str
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                str(destination),
                "--project",
                "sample-research",
                "--package",
                "sample_research",
                "--question",
                "Does the result survive a change in setup?",
                "--environment",
                environment,
            ],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_renders_both_environments_with_paths_containing_spaces(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            for environment in ("uv", "conda"):
                with self.subTest(environment=environment):
                    destination = Path(directory) / f"{environment} project"
                    result = self.run_scaffold(destination, environment)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertTrue((destination / ".gitignore").is_file())
                    command = destination / "scripts" / "commands" / "main.py"
                    self.assertIn("from sample_research", command.read_text())
                    index = (destination / "AGENTS.md").read_text()
                    self.assertIn("Does the result survive", index)
                    self.assertIn(environment, index)
                    self.assertNotIn("__envsummary__", index)
                    self.assertEqual(
                        (destination / "CLAUDE.md").read_text(), "@AGENTS.md\n"
                    )

    def test_preserves_empty_git_repository_but_refuses_existing_files(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory)
            git_metadata = destination / ".git"
            git_metadata.write_text("gitdir: existing-worktree\n")
            result = self.run_scaffold(destination, "uv")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(git_metadata.read_text(), "gitdir: existing-worktree\n")
            readme = destination / "README.md"
            readme.write_text("existing work\n")
            result = self.run_scaffold(destination, "conda")
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(readme.read_text(), "existing work\n")


if __name__ == "__main__":
    unittest.main()

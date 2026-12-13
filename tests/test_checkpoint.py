import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ENTRY = Path(__file__).resolve().parents[1] / "checkpoint.py"
MESSAGE = "Nexus RAG: checkpoint ready; engine not implemented.\n"


class CheckpointTest(unittest.TestCase):
    def run_checkpoint(self, *args: str) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as directory:
            return subprocess.run(
                [sys.executable, "-I", str(ENTRY), *args],
                cwd=directory,
                capture_output=True,
                text=True,
                check=False,
                timeout=10,
            )

    def test_fresh_process_reports_checkpoint_not_engine(self) -> None:
        result = self.run_checkpoint()
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (0, MESSAGE, ""))

    def test_help_is_available_without_running_checkpoint(self) -> None:
        result = self.run_checkpoint("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("usage: checkpoint.py", result.stdout)
        self.assertNotIn(MESSAGE, result.stdout)
        self.assertEqual(result.stderr, "")

    def test_unknown_option_is_rejected_without_success_message(self) -> None:
        result = self.run_checkpoint("--unknown")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("unrecognized arguments: --unknown", result.stderr)

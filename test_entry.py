"""Gate tests for the strangest gift tag entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent


class EntryTest(unittest.TestCase):
    def test_writes_one_utf8_line_to_clean_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, ENTRY_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, str(REPO / "main.py")],
                check=True,
                env=env,
                cwd=REPO,
            )
            output = Path(tmp) / "entry.txt"
            self.assertTrue(output.exists(), "entry.txt was not created")
            raw = output.read_bytes()
            text = raw.decode("utf-8")
            lines = [line for line in text.splitlines() if line.strip()]
            self.assertEqual(len(lines), 1, "entry must be exactly one line")
            entry = lines[0]
            self.assertGreaterEqual(len(entry), 1)
            self.assertLessEqual(len(entry), 120)
            self.assertTrue(entry.strip(), "entry must not be only whitespace")
            self.assertTrue(text.endswith("\n"), "entry file ends with one newline")
            self.assertFalse(text.endswith("\n\n"), "no blank line after the tag")
            self.assertTrue(entry.startswith("To: "), "tag opens with a recipient")
            self.assertIn(" From: ", entry, "tag names its sender")
            print(f"entry chars={len(entry)} bytes={len(entry.encode('utf-8'))}")


if __name__ == "__main__":
    unittest.main()

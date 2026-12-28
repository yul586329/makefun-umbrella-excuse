"""Tests for the umbrella entry in ~/workspace/make-fun-convert/umbrella/."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import main


class UmbrellaEntryTest(unittest.TestCase):
    def test_entry_shape(self):
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertNotIn("\n", main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("."))
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)

    def test_excuse_details_present(self):
        for token in ("I resigned", "sideways gust", "8:10 train", "dry-cleaning"):
            self.assertIn(token, main.ENTRY)

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, str(Path(__file__).parent / "main.py")],
                capture_output=True, text=True, env=env, check=True,
            )
            self.assertEqual(result.stdout.strip(), main.ENTRY)
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, main.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()

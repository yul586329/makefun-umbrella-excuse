import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import main


class EntryTest(unittest.TestCase):
    def test_entry_shape(self):
        main.validate(main.ENTRY)
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertEqual(main.ENTRY.count("."), 1)

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as directory:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": directory}
            result = subprocess.run(
                [sys.executable, "-P", "-s", "main.py"],
                check=True,
                capture_output=True,
                env=env,
                text=True,
            )
            self.assertEqual(result.stdout, main.ENTRY + "\n")
            self.assertEqual(
                (Path(directory) / "entry.txt").read_text(encoding="utf-8"),
                main.ENTRY + "\n",
            )


if __name__ == "__main__":
    unittest.main()

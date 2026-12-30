import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "setup_recording.py"

class RecordingCLI(unittest.TestCase):
    def test_standards(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--standards"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("Resolution", result.stdout)

    def test_missing_file(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(SCRIPT / "missing.mp4")],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("file not found", result.stderr)

if __name__ == "__main__":
    unittest.main()

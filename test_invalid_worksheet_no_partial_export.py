import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys


class ChangeTests(unittest.TestCase):
    def test_invalid_second_record_keeps_stdout_empty(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'input.csv'
            path.write_text('event_id,timestamp,kind,summary\na,2026-01-12T09:00:00Z,observation,First\nb,2026-01-12T09:01:00,hypothesis,Second\n', encoding='utf-8')
            result = subprocess.run([sys.executable, str(Path(__file__).with_name('timeline.py')), str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, '')
            self.assertIn('CSV row 3', result.stderr)

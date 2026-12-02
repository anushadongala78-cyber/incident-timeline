import unittest
import csv
from pathlib import Path
import subprocess
import sys


class ChangeTests(unittest.TestCase):
    def test_hypothesis_view_keeps_a_csv_header(self):
        result = subprocess.run([sys.executable, 'timeline.py', 'examples/events.csv', '--kind', 'hypothesis'],
                                cwd=Path(__file__).parent, check=True, capture_output=True, text=True)
        self.assertEqual([row['event_id'] for row in csv.DictReader(result.stdout.splitlines())], ['n3'])

import unittest
from io import StringIO
from timeline import normalize


class ChangeTests(unittest.TestCase):
    def test_padding_does_not_change_the_kind(self):
        _, row = normalize(StringIO('event_id,timestamp,kind,summary\na,2026-01-12T09:00:00Z, hypothesis ,Example\n'))[0]
        self.assertEqual(row['kind'], 'hypothesis')

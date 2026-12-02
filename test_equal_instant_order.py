import unittest
from io import StringIO
from timeline import normalize


class ChangeTests(unittest.TestCase):
    def test_tie_is_resolved_by_event_id(self):
        rows = normalize(StringIO('event_id,timestamp,kind,summary\nz,2026-01-12T10:00:00+01:00,observation,Later ID\na,2026-01-12T09:00:00Z,hypothesis,Earlier ID\n'))
        self.assertEqual([row['event_id'] for _, row in rows], ['a', 'z'])

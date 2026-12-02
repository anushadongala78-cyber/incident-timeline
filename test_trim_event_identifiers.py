import unittest
from io import StringIO
from timeline import normalize


class ChangeTests(unittest.TestCase):
    def test_whitespace_variant_is_duplicate(self):
        source = StringIO('event_id,timestamp,kind,summary\na,2026-01-12T09:00:00Z,observation,One\n a ,2026-01-12T09:02:00Z,observation,Two\n')
        with self.assertRaisesRegex(ValueError, 'duplicate event ID'):
            normalize(source)

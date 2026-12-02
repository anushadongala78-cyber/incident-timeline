import unittest
from io import StringIO
from timeline import normalize


class ChangeTests(unittest.TestCase):
    def test_duplicate_summary_column_fails_before_processing_rows(self):
        with self.assertRaisesRegex(ValueError, 'expected columns'):
            normalize(StringIO('event_id,timestamp,kind,summary,summary\n'))

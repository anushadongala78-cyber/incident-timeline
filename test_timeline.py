from io import StringIO
import unittest
from timeline import normalize, spreadsheet_text


class TimelineTests(unittest.TestCase):
    def test_orders_across_offsets(self):
        rows = normalize(StringIO('event_id,timestamp,kind,summary\nb,2026-01-12T04:20:00-05:00,hypothesis,Two\na,2026-01-12T10:15:00+01:00,observation,One\n'))
        self.assertEqual([row['event_id'] for _, row in rows], ['a', 'b'])

    def test_spreadsheet_text_is_escaped(self):
        self.assertEqual(spreadsheet_text('  =1+1'), "'  =1+1")
        self.assertEqual(spreadsheet_text('normal text'), 'normal text')

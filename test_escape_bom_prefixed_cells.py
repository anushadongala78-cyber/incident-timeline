import unittest
from timeline import spreadsheet_text


class ChangeTests(unittest.TestCase):
    def test_preserves_original_text_with_escape(self):
        self.assertEqual(spreadsheet_text('\ufeff=1+1'), "'\ufeff=1+1")

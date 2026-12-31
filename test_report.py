import unittest
from pathlib import Path

from openpyxl import load_workbook


class ExportContract(unittest.TestCase):
    def test_compatibility_columns_match(self):
        book = load_workbook(Path(__file__).parent / "data/Output.xlsx", read_only=True)
        try:
            rows = book.active.values
            header = next(rows)
            self.assertEqual(len(header), 15)
            self.assertEqual(header[:2], ("URL_ID", "URL"))
            first = header.index("AVG SENTENCE LENGTH")
            second = header.index("AVG NUMBER OF WORDS PER SENTENCE")
            count = 0
            for row in rows:
                self.assertIsNotNone(row[first])
                self.assertEqual(row[first], row[second])
                count += 1
            self.assertGreater(count, 0)
        finally:
            book.close()

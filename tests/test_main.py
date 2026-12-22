import tempfile
import unittest
from pathlib import Path
from decimal import Decimal
from main import add, history, stats

class PriceTests(unittest.TestCase):
    def test_history_sort_filter_and_stats(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'prices.csv'
            add(path, 'Headphones', 'Shop B', '1499.50', '2026-01-10')
            add(path, 'headphones', 'Shop A', '1299', '2026-01-01')
            add(path, 'Other item', 'Shop C', '10', '2026-01-02')
            rows = history(path, 'HEADPHONES')
            self.assertEqual([row['price'] for row in rows], [Decimal('1299'), Decimal('1499.50')])
            low, high, latest = stats(rows)
            self.assertEqual(low['store'], 'Shop A')
            self.assertEqual(high, latest)
    def test_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(history(Path(folder) / 'missing.csv', 'Headphones'), [])
            self.assertIsNone(stats([]))
    def test_invalid_price(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'prices.csv'
            for value in ['0', '-1', 'NaN', 'Infinity']:
                with self.subTest(value=value):
                    with self.assertRaises(ValueError):
                        add(path, 'Headphones', 'Shop A', value)
            self.assertFalse(path.exists())

if __name__ == '__main__':
    unittest.main()

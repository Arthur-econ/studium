import datetime as dt
import unittest

import dashboard as D


class TestDashboard(unittest.TestCase):
    def test_fill_calendar_adds_missing_days(self):
        rows = {dt.date(2026, 1, 1): (10, 5.0), dt.date(2026, 1, 3): (12, 6.0)}
        days = D.fill_calendar(rows)
        self.assertEqual(len(days), 3)
        self.assertIsNone(days[1]["rides"])

    def test_rolling_mean_skips_missing(self):
        out = D.rolling_mean([10, None, 10, 10, 10], window=7, min_periods=4)
        self.assertEqual(out[-1], 10)
        self.assertIsNone(out[2])

    def test_robust_z_flags_outlier(self):
        z = D.robust_z([10, 11, 9, 10, 12, 10, 100])
        self.assertGreater(z[-1], 3.5)
        self.assertLess(abs(z[0]), 1)

    def test_pearson_perfect(self):
        self.assertAlmostEqual(D.pearson([1, 2, 3], [2, 4, 6]), 1.0)


if __name__ == "__main__":
    unittest.main()

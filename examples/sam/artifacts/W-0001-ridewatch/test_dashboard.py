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


class TestMyRewrite(unittest.TestCase):
    """Tests I wrote myself (sam, 2027-02-09)."""

    def make_days(self, n_weeks=8, weekday=1000, weekend=700):
        start = dt.date(2026, 1, 5)  # a monday
        rows = {}
        for i in range(n_weeks * 7):
            d = start + dt.timedelta(days=i)
            base = weekday if d.weekday() < 5 else weekend
            rows[d] = (base + (i * 37) % 60 - 30, 10.0)  # small wobble, no randomness
        return rows

    def test_one_huge_day_flags_only_itself(self):
        rows = self.make_days()
        big = dt.date(2026, 1, 21)  # a wednesday
        rows[big] = (rows[big][0] * 10, 10.0)
        flags = D.flag_anomalies(D.fill_calendar(rows))
        self.assertEqual([f["date"] for f in flags], [big])

    def test_doubling_everything_changes_nothing(self):
        rows = self.make_days()
        rows[dt.date(2026, 1, 21)] = (5000, 10.0)
        doubled = {d: (r * 2, t) for d, (r, t) in rows.items()}
        a = D.flag_anomalies(D.fill_calendar(rows))
        b = D.flag_anomalies(D.fill_calendar(doubled))
        self.assertEqual([f["date"] for f in a], [f["date"] for f in b])

    def test_all_missing_does_not_crash(self):
        self.assertEqual(D.robust_z([None, None]), [None, None])

    def test_weekday_with_no_data_is_left_out(self):
        rows = {dt.date(2026, 1, 5): (10, 1.0)}  # only a monday
        self.assertEqual(list(D.weekday_profile(D.fill_calendar(rows))), [0])


if __name__ == "__main__":
    unittest.main()

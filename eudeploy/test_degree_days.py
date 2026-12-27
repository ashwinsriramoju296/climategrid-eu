import unittest

from eudeploy.degree_days import (
    cooling_energy_kwh,
    degree_days,
    monthly_totals,
    site_report,
)


class DegreeDaysTest(unittest.TestCase):
    def test_hot_week_gives_cooling_only(self):
        hdd, cdd = degree_days([20, 25, 30], 18.0)
        self.assertEqual(hdd, 0.0)
        self.assertEqual(cdd, 21.0)

    def test_cold_week_gives_heating_only(self):
        hdd, cdd = degree_days([10, 15, 5], 18.0)
        self.assertEqual(hdd, 24.0)
        self.assertEqual(cdd, 0.0)

    def test_days_at_base_are_zero(self):
        self.assertEqual(degree_days([18, 18], 18.0), (0.0, 0.0))

    def test_cooling_energy_formula(self):
        self.assertEqual(cooling_energy_kwh(21.0, 100.0, 30.0), 1512.0)

    def test_site_report_fields(self):
        report = site_report([20, 25, 30], 18.0, 100.0, 30.0)
        self.assertEqual(report["days"], 3)
        self.assertEqual(report["cdd"], 21.0)
        self.assertEqual(report["cooling_kwh"], 1512.0)

    def test_monthly_totals(self):
        totals = monthly_totals({"jan": [10], "jul": [30]}, 18.0)
        self.assertEqual(totals["jan"], (8.0, 0.0))
        self.assertEqual(totals["jul"], (0.0, 12.0))


if __name__ == "__main__":
    unittest.main()

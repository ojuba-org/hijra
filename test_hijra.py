import unittest
import hijra


class TestHijraMonthDays(unittest.TestCase):
    def test_hijri_month_days_matches_absolute_diff(self):
        for y in (1427, 1445, 1446):
            for m in range(1, 13):
                self.assertEqual(
                    hijra.hijri_month_days_(y, m),
                    hijra.hijri_month_days(y, m),
                    f"mismatch for {y}-{m}",
                )


if __name__ == "__main__":
    unittest.main()

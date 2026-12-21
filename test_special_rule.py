import unittest

from rules import control_barrier
from test_rules import SPECIAL_CASES


class TestSpecialRule(unittest.TestCase):
    def test_special_cases(self):
        expected_results = {
            "TC3": True,
            "TC4": True,
            "TC5": False,
            "TC6": False,
            "TC7": True,
            "TC8": True,
        }

        for number, case in enumerate(SPECIAL_CASES, start=3):
            test_id = f"TC{number}"
            with self.subTest(test_id=test_id):
                actual = control_barrier(*case)
                self.assertEqual(actual, expected_results[test_id])


if __name__ == "__main__":
    unittest.main()


import unittest

from rules import detect_risk, control_barrier
from test_rules import LIMIT_CASES, SPECIAL_CASES


class TestAquasential(unittest.TestCase):

    def test_limit_cases(self):
        for distance, adult, expected in LIMIT_CASES:
            with self.subTest(distance=distance):
                self.assertEqual(
                    detect_risk(distance, adult), expected
                )

    def test_special_cases(self):
        for danger, raised, seconds, expected in SPECIAL_CASES:
            with self.subTest(seconds=seconds):
                self.assertEqual(
                    control_barrier(danger, raised, seconds),
                    expected
                )

    def test_invalid_time(self):
        with self.assertRaises(ValueError):
            control_barrier(False, True, -1)


if __name__ == "__main__":
    unittest.main()


# from Volume I run python3 -m unittest tests.test_f01_even_or_odd -v
# for all tests in Volume I: python3 -m unittest discover -s tests -v

import unittest

from exercises.f01_even_or_odd import (
    even_or_odd_v1,
    even_or_odd_v2,
    even_or_odd_v3,
    even_or_odd_v4,
    even_or_odd_v5,
    even_or_odd_v6,
    even_or_odd_v7,
    even_or_odd_v8,
    even_or_odd_v9,
    even_or_odd_v10,
)

IMPLEMENTATIONS = [
    even_or_odd_v1,
    even_or_odd_v2,
    even_or_odd_v3,
    even_or_odd_v4,
    even_or_odd_v5,
    even_or_odd_v6,
    even_or_odd_v7,
    even_or_odd_v8,
    even_or_odd_v9,
    even_or_odd_v10,
]

class TestEvenOrOdd(unittest.TestCase):

    def check_implementation(self, number, expected):
        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
                number=number
            ):
                self.assertEqual(
                    implementation(number),
                    expected
                )

    def test_positive_even(self):
        self.check_implementation(10, "Even")

    def test_positive_odd(self):
        self.check_implementation(7, "Odd")

    def test_zero(self):
        self.check_implementation(0, "Even")

    def test_negative_even(self):
        self.check_implementation(-8, "Even")

    def test_negative_odd(self):
        self.check_implementation(-3, "Odd")

    def test_one(self):
        self.check_implementation(1, "Odd")

    def test_large_even(self):
        self.check_implementation(10**100, "Even")

    def test_large_odd(self):
        self.check_implementation(10**100 + 1, "Odd")

if __name__ == "__main__":
    unittest.main()



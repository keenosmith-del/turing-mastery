# Run tests: python3 -m unittest tests.test_f02_largest_number -v

import unittest

from itertools import permutations

from exercises.f02_largest_number import (
    largest_number_v1,
    largest_number_v2,
    largest_number_v3,
    largest_number_v4,
    largest_number_v5,
    largest_number_v6,
    largest_number_v7,
    largest_number_v8,
)

IMPLEMENTATIONS = [
    largest_number_v1,
    largest_number_v2,
    largest_number_v3,
    largest_number_v4,
    largest_number_v5,
    largest_number_v6,
    largest_number_v7,
    largest_number_v8,
]

class TestLargestNumber(unittest.TestCase):

    def check_implementations(self, a, b, c, expected):
        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
                a=a,
                b=b,
                c=c,
            ):
                self.assertEqual(
                    implementation(a, b, c),
                    expected
                )

    def test_first_is_largest(self):
        self.check_implementations(10, 5, 3, 10)

    def test_second_is_largest(self):
        self.check_implementations(2, 10, 3, 10)

    def test_third_is_largest(self):
        self.check_implementations(2, 5, 10, 10)

    def test_all_negative(self):
        self.check_implementations(-10, -5, -3, -3)

    def test_mixed_signs(self):
        self.check_implementations(-10, 5, -3, 5)

    def test_zero_is_largest(self):
        self.check_implementations(-10, 0, -3, 0)

    def test_all_zero(self):
        self.check_implementations(0, 0, 0, 0)

    def test_all_equal(self):
        self.check_implementations(7, 7, 7, 7)

    def test_first_and_second_equal(self):
        self.check_implementations(10, 10, 5, 10)

    def test_first_and_third_equal(self):
        self.check_implementations(10, 5, 10, 10)

    def test_second_and_third_equal(self):
        self.check_implementations(5, 10, 10, 10)

    def test_large_integers(self):
        self.check_implementations(
            10**100,
            10**200,
            10**150,
            10**200
        )

    def test_all_permutations(self):
        for a, b, c in permutations((2, 5, 10)):
            self.check_implementations(a, b, c, 10)

if __name__ == "__main__":
    unittest.main()




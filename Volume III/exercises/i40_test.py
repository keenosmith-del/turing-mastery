# Run python -m unittest i40_test.py

import unittest

from i40_bounded_withdrawal import withdraw

class WithdrawTests(unittest.TestCase):

    def test_valid_withdrawals(self) -> None:
        cases = [
            (1000, 300, 700),
            (1000, 1000, 0),
            (1000, 1, 999),
            (1, 1, 0),
        ]

        for balance, amount, expected in cases:
            with self.subTest(balance=balance, amount=amount):
                self.assertEqual(withdraw(balance, amount), expected)

    def test_invalid_withdrawals(self) -> None:
        cases = [
            (-100, 50),
            (1000, 0),
            (1000, -100),
            (100, 101),
            (0, 1),
        ]

        for balance, amount in cases:
            with self.subTest(balance=balance, amount=amount):
                with self.assertRaises(ValueError):
                    withdraw(balance, amount)

if __name__ == "__main__":
    unittest.main()

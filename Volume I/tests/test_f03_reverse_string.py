
import unittest

from exercises.f03_reverse_string import (
    reverse_string_v1,
    reverse_string_v2,
    reverse_string_v3,
    reverse_string_v4,
    reverse_string_v5,
    reverse_string_v6,
    reverse_string_v7,
    reverse_string_v8,
    reverse_string_v9,
)


IMPLEMENTATIONS = [
    reverse_string_v1,
    reverse_string_v2,
    reverse_string_v3,
    reverse_string_v4,
    reverse_string_v5,
    reverse_string_v6,
    reverse_string_v7,
    reverse_string_v8,
    reverse_string_v9,
]


class TestReverseString(unittest.TestCase):

    def check_implementations(
        self,
        text: str,
        expected: str,
        implementations=IMPLEMENTATIONS,
    ) -> None:

        for implementation in implementations:
            with self.subTest(
                implementation=implementation.__name__,
                text=text,
            ):
                self.assertEqual(
                    implementation(text),
                    expected,
                )

    def test_regular_string(self):
        self.check_implementations("keeno", "oneek")

    def test_empty_string(self):
        self.check_implementations("", "")

    def test_single_character(self):
        self.check_implementations("a", "a")

    def test_even_length(self):
        self.check_implementations("abcd", "dcba")

    def test_odd_length(self):
        self.check_implementations("abcde", "edcba")

    def test_repeated_characters(self):
        self.check_implementations("aaaaa", "aaaaa")

    def test_palindrome(self):
        self.check_implementations("racecar", "racecar")

    def test_mixed_case(self):
        self.check_implementations("Python", "nohtyP")

    def test_numeric_string(self):
        self.check_implementations("12345", "54321")

    def test_spaces(self):
        self.check_implementations(
            "hello world",
            "dlrow olleh",
        )

    def test_punctuation(self):
        self.check_implementations(
            "Hello!",
            "!olleH",
        )

    def test_leading_and_trailing_whitespace(self):
        self.check_implementations(
            "  abc ",
            " cba  ",
        )

    def test_escape_characters(self):
        self.check_implementations(
            "a\nb\tc",
            "c\tb\na",
        )

    def test_unicode_characters(self):
        self.check_implementations(
            "café",
            "éfac",
        )

    def test_unicode_combining_characters(self):
        self.check_implementations(
            "e\u0301",
            "\u0301e",
        )

    def test_large_string(self):
        text = "abcde" * 1000
        expected = "edcba" * 1000

        # Exclude recursion because of its stack limit.
        self.check_implementations(
            text,
            expected,
            implementations=IMPLEMENTATIONS[:-1],
        )

    def test_double_reversal(self):
        test_strings = [
            "",
            "a",
            "keeno",
            "Python",
            "hello world",
            "12345",
            "café",
        ]

        for implementation in IMPLEMENTATIONS:
            for text in test_strings:
                with self.subTest(
                    implementation=implementation.__name__,
                    text=text,
                ):
                    self.assertEqual(
                        implementation(implementation(text)),
                        text,
                    )

    def test_length_preservation(self):
        text = "Hello, Python!"

        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
            ):
                result = implementation(text)

                self.assertEqual(len(result), len(text))

    def test_original_string_unchanged(self):
        text = "keeno"

        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
            ):
                implementation(text)

                self.assertEqual(text, "keeno")


if __name__ == "__main__":
    unittest.main()


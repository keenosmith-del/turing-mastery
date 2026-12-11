import unittest

from string import ascii_letters

from exercises.f04_count_letters import (
    count_letters_original,
    count_letters_v1,
    count_letters_v2,
    count_letters_v3,
    count_letters_v4,
    count_letters_v5,
    count_letters_v6,
    count_letters_v7,
    count_letters_v8,
)

IMPLEMENTATIONS = (
    count_letters_v1,
    count_letters_v2,
    count_letters_v3,
    count_letters_v4,
    count_letters_v5,
    count_letters_v6,
    count_letters_v7,
    count_letters_v8,
)


class TestCountLetters(unittest.TestCase):

    def check_implementations(
        self,
        text: str,
        expected: tuple[int, int],
    ) -> None:

        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
                text=text,
            ):
                self.assertEqual(
                    implementation(text),
                    expected,
                )

    def test_single_word(self):
        self.check_implementations("Python", (1, 5))

    def test_multiple_words(self):
        self.check_implementations("Hello World", (3, 7))

    def test_no_letters(self):
        self.check_implementations("123!", (0, 0))

    def test_empty_string(self):
        self.check_implementations("", (0, 0))

    def test_only_vowels(self):
        self.check_implementations(
            "AEIOUaeiou",
            (10, 0),
        )

    def test_only_consonants(self):
        self.check_implementations(
            "bcdfgBCDFG",
            (0, 10),
        )

    def test_letter_y(self):
        self.check_implementations("yY", (0, 2))

    def test_mixed_numbers_and_letters(self):
        self.check_implementations("a1b2", (1, 1))

    def test_whitespace(self):
        self.check_implementations(" \t\n\r", (0, 0))

    def test_punctuation(self):
        self.check_implementations(
            "Hello, Python!",
            (3, 8),
        )

    def test_accented_characters(self):
        self.check_implementations("café", (1, 2))

    def test_non_ascii_letters(self):
        self.check_implementations(
            "中文éßñ",
            (0, 0),
        )

    def test_unicode_case_mapping(self):
        self.check_implementations(
            "Kſİı",
            (0, 0),
        )

    def test_fullwidth_letters(self):
        self.check_implementations(
            "ＡＢｃ",
            (0, 0),
        )

    def test_emoji(self):
        self.check_implementations("a🙂b", (1, 1))

    def test_combining_character(self):
        self.check_implementations(
            "e\u0301",
            (1, 0),
        )

    def test_complete_alphabet(self):
        self.check_implementations(
            ascii_letters,
            (10, 42),
        )

    def test_large_input(self):
        text = "aB1!" * 10_000

        self.check_implementations(
            text,
            (10_000, 10_000),
        )

    def test_every_ascii_character(self):
        for code in range(128):
            char = chr(code)

            if char in "AEIOUaeiou":
                expected = (1, 0)

            elif char in ascii_letters:
                expected = (0, 1)

            else:
                expected = (0, 0)

            self.check_implementations(
                char,
                expected,
            )

    def test_case_invariance(self):
        test_strings = [
            "Hello World!",
            "Python123",
            "yY",
            "",
        ]

        for implementation in IMPLEMENTATIONS:
            for text in test_strings:
                with self.subTest(
                    implementation=implementation.__name__,
                    text=text,
                ):
                    self.assertEqual(
                        implementation(text),
                        implementation(text.swapcase()),
                    )

    def test_concatenation_property(self):
        first = "Hello!"
        second = " Python123"

        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
            ):
                v1, c1 = implementation(first)
                v2, c2 = implementation(second)

                self.assertEqual(
                    implementation(first + second),
                    (v1 + v2, c1 + c2),
                )

    def test_total_letter_count(self):
        text = "Hello Python! 123 café"

        expected = sum(char in ascii_letters for char in text)

        for implementation in IMPLEMENTATIONS:
            with self.subTest(
                implementation=implementation.__name__,
            ):
                vowels, consonants = implementation(text)

                self.assertEqual(
                    vowels + consonants,
                    expected,
                )

    def test_original_implementation_defect(self):
        # Educational demonstration of the original bug.
        self.assertEqual(
            count_letters_original("123!"),
            (0, 4),
        )

        self.assertNotEqual(
            count_letters_original("123!"),
            (0, 0),
        )


if __name__ == "__main__":
    unittest.main()

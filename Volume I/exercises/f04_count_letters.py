# F04 | Count vowels and consonants

import re

from collections import Counter
from string import ascii_letters

VOWEL_CHARS = frozenset("AEIOUaeiou")
CONSONANT_CHARS = frozenset(ascii_letters) - VOWEL_CHARS


# Original implementation: contains a classification defect
def count_letters_original(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    vowels_list = ["A", "a", "E", "e", "I", "i", "O", "o", "U", "u"]

    for i in range(0, len(text)):
        if text[i] in vowels_list:
            vowels += 1
        else:
            consonants += 1

    return vowels, consonants


# Approach 1: Corrected original implementation
def count_letters_v1(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    vowels_list = ["A", "a", "E", "e", "I", "i", "O", "o", "U", "u"]

    for i in range(len(text)):
        if text[i] in vowels_list:
            vowels += 1

        elif "A" <= text[i] <= "Z" or "a" <= text[i] <= "z":
            consonants += 1

    return vowels, consonants


# Approach 2: Direct iteration
def count_letters_v2(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    for char in text:
        if char in "AEIOUaeiou":
            vowels += 1

        elif "A" <= char <= "Z" or "a" <= char <= "z":
            consonants += 1

    return vowels, consonants


# Approach 3: ASCII validation and normalisation
def count_letters_v3(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    for char in text:
        if not char.isascii() or not char.isalpha():
            continue

        if char.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

    return vowels, consonants


# Approach 4: Set membership
def count_letters_v4(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    for char in text:
        if char in VOWEL_CHARS:
            vowels += 1

        elif char in CONSONANT_CHARS:
            consonants += 1

    return vowels, consonants


# Approach 5: Generator expressions
def count_letters_v5(text: str) -> tuple[int, int]:
    vowels = sum(char in VOWEL_CHARS for char in text)

    consonants = sum(char in CONSONANT_CHARS for char in text)

    return vowels, consonants


# Approach 6: Frequency counting
def count_letters_v6(text: str) -> tuple[int, int]:
    frequencies = Counter(text)

    vowels = sum(frequencies[char] for char in VOWEL_CHARS)

    consonants = sum(frequencies[char] for char in CONSONANT_CHARS)

    return vowels, consonants


# Approach 7: Regular expressions
def count_letters_v7(text: str) -> tuple[int, int]:
    vowels = len(re.findall(r"[AEIOUaeiou]", text))

    letters = len(re.findall(r"[A-Za-z]", text))

    return vowels, letters - vowels


# Approach 8: ASCII character codes
def count_letters_v8(text: str) -> tuple[int, int]:
    vowels = 0
    consonants = 0

    vowel_codes = {97, 101, 105, 111, 117}

    for char in text:
        code = ord(char)

        if 65 <= code <= 90:
            code += 32

        if 97 <= code <= 122:
            if code in vowel_codes:
                vowels += 1
            else:
                consonants += 1

    return vowels, consonants


# Manual execution
def main() -> None:
    text = input("Enter a string: ")

    implementations = [
        count_letters_original,
        count_letters_v1,
        count_letters_v2,
        count_letters_v3,
        count_letters_v4,
        count_letters_v5,
        count_letters_v6,
        count_letters_v7,
        count_letters_v8,
    ]

    print(f"\nOriginal string: {text!r}\n")

    for implementation in implementations:
        vowels, consonants = implementation(text)

        print(
            f"{implementation.__name__:<25} "
            f"Vowels: {vowels}, "
            f"Consonants: {consonants}"
        )


# Entry point
if __name__ == "__main__":
    main()

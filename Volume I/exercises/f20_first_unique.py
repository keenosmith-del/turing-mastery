# F20 | Find the first non-repeating character
# Run python3 exercises/f20_first_unique.py
# Doesn't take case into account. Counter creates key-value pairs Counter({'a': 3, 'n': 2, 'b': 1})

from collections import Counter

def first_unique(text: str) -> str | None:
    counts = Counter(text)

    first = next((item for item, count in counts.items() if count == 1), None)

    return first

def main() -> None:
    text = input("Enter string: ")

    print(f"{text} -> {first_unique(text)}")

if __name__ == "__main__":
    main()



# B16 | Build a word frequency dictionary
import string
from collections import Counter

def word_frequency(text: str) -> dict[str, int]:
    tokens = text.split()
    counts = {}

    for token in tokens:
        word = token.strip(string.punctuation)
        word = word.casefold()

        if not word:
            continue

        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    return counts

def main() -> None:
    text = "Hello, hello! how's Python"
    print(f"Word frequency: {word_frequency(text)}")

if __name__ == "__main__":
    main()




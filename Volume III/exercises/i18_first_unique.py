# I18 | Find the first unique character

from collections import Counter


def first_unique(text: str) -> int:
    counts = Counter(text)

    for index, char in enumerate(text):
        if counts[char] == 1:
            return index

    return -1


def main():
    text = "loveleetcode"
    print(f"First unique: {first_unique(text)}")


if __name__ == "__main__":
    main()

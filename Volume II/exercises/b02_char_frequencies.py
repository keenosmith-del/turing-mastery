# B02 | Count character frequencies

from collections import Counter

def char_frequencies(text: str) -> dict[str, int]:
    return dict(Counter(text))

def main() -> None:
    text = ""

    print(f"Counter: {char_frequencies(text)}")

if __name__ == "__main__":
    main()


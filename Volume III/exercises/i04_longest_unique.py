# I04 | Longest substring without repeats

def longest_unique(text: str) -> int:
    longest = 0

    for i in range(len(text)):
        seen = set()

        for j in range(i, len(text)):
            char = text[j]

            if char in seen:
                break

            seen.add(char)

            if len(seen) > longest:
                longest = len(seen)

    return longest

def main() -> None:
    text = "abcabcbb"

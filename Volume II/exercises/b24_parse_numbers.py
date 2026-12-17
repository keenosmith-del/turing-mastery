# B24 | Parse delimiter integer input
import re

def parse_numbers(text: str) -> list[int]:
    if not text.strip():
        return []

    result = []

    for field in text.split(","):
        field = field.strip()

        if re.fullmatch(r"[+-]?[0-9]+", field) is None:
            raise ValueError(f"Invalid integer: {field!r}")

        result.append(int(field))

    return result

def main() -> None:
    text = " 1, -2, +03 "

    try:
        print(f"Numbers parsed: {parse_numbers(text)}")
    except ValueError as e:
        print(f"{e}")

if __name__ == "__main__":
    main()

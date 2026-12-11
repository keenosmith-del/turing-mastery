# F17 | Validate an integer string
# Reject empty string, internal spaces, underscores, decimal points and non-ascii digits
# Accept surrounding whitespace and leading + or -


def parse_integer(text: str) -> int:
    text = text.strip()

    if not text:
        raise ValueError("Empty string")

    digits = text

    if text[0] in "+-":
        digits = text[1:]

    if not digits:
        raise ValueError("No digits provided")

    for char in digits:
        if not ("0" <= char <= "9"):
            raise ValueError("Invalid character")

    return int(text)


def main() -> None:
    text = input("Enter string to validate: ")

    try:
        print(f"Validated integer: {parse_integer(text)}")
    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

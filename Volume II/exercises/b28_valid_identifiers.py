#B28 | Normalise and validate record identifiers
import re
import keyword

def valid_identifiers(values: list[str]) -> list[str]:
    result = []
    for value in values:
        value = value.strip()
        if (re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", value) and not keyword.iskeyword(value)):
            result.append(value)

    return result

def main() -> None:
    values = [" user_1 ", "2bad", "class", "_ok"]
    print(f"Valid: {valid_identifiers(values)}")

if __name__ == "__main__":
    main()

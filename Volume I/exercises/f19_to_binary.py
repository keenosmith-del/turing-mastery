# F19 | Convert decimal to binary
# Run python3 exercises/f19_to_binary.py

def to_binary(number: int) -> str:
    if number < 0:
        raise ValueError("Cannot be negative")
    
    if number == 0:
        return str(number)

    text = ""

    while number > 0:
        remainder = number % 2
        number //= 2
        text += str(remainder)

    return text[::-1]

def main() -> None:
    number = int(input("Enter number: "))

    try:
        print(f"Decimal: {number}, Binary: {to_binary(number)}")
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()


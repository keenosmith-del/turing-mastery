# F16 | Reverse an integer


def reverse_integer(number: int) -> int:
    is_negative = number < 0
    number = abs(number)
    reversed_number = 0

    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10

    if is_negative:
        return -reversed_number

    return reversed_number


def main() -> None:
    number = int(input("Enter number: "))

    print(f"{number} reversed: {reverse_integer(number)}")


if __name__ == "__main__":
    main()

# F16 | Reverse an integer
# Reverse decimal digits, preserve the sign, discard leading zeros in result


def reverse_integer(number: int) -> int:
    if number == 0:
        return 0

    is_negative = False

    if number < 0:
        is_negative = True

    number = abs(number)

    old_number_str = str(number)
    new_number = ""

    for digit in old_number_str:
        if digit != 0:
            new_number = f"{digit}{new_number}"

    if is_negative:
        return -int(new_number)

    return int(new_number)


def main() -> None:
    number = int(input("Enter number: "))

    print(f"{number} reversed: {reverse_integer(number)}")


if __name__ == "__main__":
    main()

# F06 | Calculate a factorial

def factorial(number: int) -> int:
    if number < 0:
        raise ValueError("Number cannot be negative")

    result = 1

    for i in range(2, number + 1):
        result *= i

    return result


def main() -> None:
    number = int(input("Enter number: "))

    try:
        print(f"{number}!: {factorial(number)}")
    except ValueError as error:
        print(f"ValueError: {error}")


if __name__ == "__main__":
    main()

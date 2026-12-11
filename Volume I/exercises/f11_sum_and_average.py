# F11 | Calculate sum and average


def sum_and_average(numbers: list[int | float]) -> tuple[int | float, float]:

    if not numbers:
        raise ValueError("List cannot be empty")

    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)

    return total, average


def main() -> None:
    try:
        numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))

        total, average = sum_and_average(numbers)

        print(f"Sum: {total}")
        print(f"Average: {average}")

    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

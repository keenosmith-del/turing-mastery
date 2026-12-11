# F17 | Find minimum and maximum in one pass
# Return minimum and maximum in list without min(), max() or sorting. Raise ValueError if empty


def find_bounds(numbers: list[int]) -> tuple[int, int]:
    if len(numbers) == 0:
        raise ValueError("List cannot be empty")

    if len(numbers) == 1:
        return numbers[0], numbers[0]

    minimum = numbers[0]
    maximum = numbers[0]

    for number in numbers:
        if number < minimum:
            minimum = number

        if number > maximum:
            maximum = number

    return minimum, maximum


def main() -> None:
    user_input = input("Enter list of numbers separated by comma: ")

    if user_input == "":
        numbers = []
    else:
        numbers = [int(num.strip()) for num in user_input.split(",")]

    try:
        minimum, maximum = find_bounds(numbers)
        print(f"Minimum: {minimum}, Maximum: {maximum}")
    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

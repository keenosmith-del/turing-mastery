# B03 Find the second-largest distinct number
# Run python3 exercises/b03_second_largest.py

def second_largest(values: list[int]) -> int:
    if len(values) == 0 or len(values) == 1:
        raise ValueError("List cannot be less than 2")

    largest_num = None
    second_largest = None

    for i in range(len(values)):
        if largest_num is None or values[i] > largest_num:
            second_largest = largest_num
            largest_num = values[i]

        if values[i] != largest_num and (second_largest is None or values[i] > second_largest):
            second_largest = values[i]

    if second_largest is None:
        raise ValueError("List of same values")

    return second_largest

def main() -> None:
    values = [4, 9, 9, 2, 7]

    try:
        print(f"Second largest: {second_largest(values)}")
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()



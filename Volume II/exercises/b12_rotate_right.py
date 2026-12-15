# B12 | Rotate a list to the right k positions
# note: shift one position left is shifted = items[1:] + items[:1]
# Run python3 exercises/b12_rotate_right.py


def rotate_right(values: list[int], k: int) -> list[int]:
    if not values:
        return []

    # account for negative k?
    k %= len(values)

    # return values[-k:] + values[:-k] if k else values.copy()
    if k:
        return values[-k:] + values[:-k]
    else:
        return values.copy()


def main() -> None:
    values = [1, 2, 3, 4, 5]
    k = 2

    print(f"Shifted: {rotate_right(values, k)}")


if __name__ == "__main__":
    main()

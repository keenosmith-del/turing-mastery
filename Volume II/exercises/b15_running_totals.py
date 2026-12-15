# B15 | Create running totals


def running_totals(values: list[int]) -> list[int]:
    total = 0
    combined_total = []

    for value in values:
        total += value
        combined_total.append(total)

    return combined_total


def main() -> None:
    values = [3, -1, 4, 0]

    print(f"Running totals: {running_totals(values)}")


if __name__ == "__main__":
    main()

# B01 | Remove duplicates while preserving order
# Run python3 exercises/b01_unique_in_order.py

def unique_in_order(values: list[int]) -> list[int]:
    seen = set()
    result = []

    for value in values:
        if value not in seen:
            seen.add(value)
            result.append()

    return result

def main() -> None:
    values = [5, 3, 1, 3, 2, 1] # [5, 3, 1, 2]

    print(f"Unique values: {unique_in_order(values)}")

if __name__ == "__main__":
    main()

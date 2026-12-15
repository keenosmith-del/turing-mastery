# B06 | Identify missing integers
# Run python3 exercises/b06_missing_numbers.py

def missing_integers(values: list[int], n: int) -> list[int]:
    if n < 0:
        raise ValueError("Range invalid")

    missing = []

    for i in range(1, n + 1):
        if i not in values:
            missing.append(i)

    return missing

def main() -> None:
    values = []
    range = 0

    try:
        print(f"Missing values: {missing_integers(values, range)}")
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()


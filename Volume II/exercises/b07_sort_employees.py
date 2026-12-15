# B07 | Sort record using multiple attributes
# Run python3 exercises/b07_sort_employees.py

from operator import itemgetter

# Approach 1:
def sort_employees_v1(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    # sort by index 0 in ascending order
    sorted_data = sorted(records, key=itemgetter(0))

    # sort by index 1 in descending order
    sorted_data = sorted(sorted_data, key=itemgetter(1), reverse=True)

    return sorted_data

# Approach 2:
def sort_employees_v2(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return sorted(records, key=lambda record: (-record[1], record[0]))


def main() -> None:
    records = [("Zoe", 50), ("Ben", 70), ("Amy", 70)]

    print(f"Sorted: {sort_employees_v1(records)}")

if __name__ == "__main__":
    main()

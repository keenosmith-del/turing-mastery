# B19 |Find the most frequent value
# Run python3 exercises/b19_most_frequent.py

from collections import Counter


# Approach 1
def most_frequent(values: list[int]) -> int:
    if not values:
        raise ValueError("List cannot be empty")

    counts = Counter(values)

    return min(counts, key=lambda n: (-counts[n],))


# Approach 2: manual
def most_frequent_v2(values: list[int]) -> int:
    if not values:
        raise ValueError("List cannot be empty")

    counts = {}

    for value in values:
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1

    best = None
    highest_frequency = 0

    for value, frequency in counts.items():
        if frequency > highest_frequency:
            best = value
            highest_frequency = frequency

    return best

# Approach 3: given
def most_frequent_v3(values: list[int]) -> int:
    if not values:
        raise ValueError("List cannot be empty")

    counts = Counter(values)

    return max(counts, key=counts.get)


def main() -> None:
    values = [4, 2, 2, 4, 3]

    try:
        print(f"Most frequent: {most_frequent_v2(values)}")
    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

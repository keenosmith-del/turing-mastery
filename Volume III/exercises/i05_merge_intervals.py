# I05 | Merge overlapping intervals

def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    if not intervals:
        return []

    sorted_intervals = sorted(intervals)
    result = []

    for interval in sorted_intervals:
        current_start = interval[0]
        current_end = interval[1]

        if not result:
            result.append([current_start, current_end])
            continue

        previous_end = result[-1][1]

        if current_start <= previous_end:
            if current_end > previous_end:
                result[-1][1] = current_end
        else:
            result.append([current_start, current_end])

    return result

def main() -> None:
    intervals = [[1, 3], [2, 6], [8, 10], [10, 12]]
    print(f"Merge intervals: {merge_intervals(intervals)}")

if __name__ == "__main__":
    main()


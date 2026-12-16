# B21 | Find all matching indices
# Run python3 exercises/b22_matching_indices.py

def matching_indices(values: list[int], target: int) -> list[int]:
    indices = []

    for i in range(len(values)):
        if values[i] == target:
            indices.append(i)

    return indices

def main() -> None:
    values = [1, 2]
    target = 3

    print(f"Matching indices: {matching_indices(values, target)}")

if __name__ == "__main__":
    main()

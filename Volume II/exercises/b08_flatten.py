# B08 | Flatten a two-dimensional list
# Run python3 exercises/b08_flatten.py
# append vs extend: if values = [1, 2] then values.append([3, 4]) = [1, 2, [3, 4]] and values.extend([3, 4]) = [1, 2, 3, 4]

# Approach 1
def flatten_v1(rows: list[list[int]]) -> list[int]:
    flattened = []

    for row in rows:
        for item in row:
            flattened.append(item)

    return flattened

# Approach 2
def flatten_v2(rows: list[list[int]]) -> list[int]:
    flattened = []

    for row in rows:
        flattened.extend(row)

    return flattened

def main() -> None:
    array = [[1, 2], [], [3, 4]]

    print(f"Flattened: {flatten_v1(array)}")

if __name__ == "__main__":
    main()


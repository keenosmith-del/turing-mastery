# B14 | Transpose rectangular matrix


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    if not matrix:
        return []

    columns = len(matrix[0])

    for row in matrix:
        if len(row) != columns:
            raise ValueError("Matrix must be rectangular")

    transposed = []

    for i in range(columns):
        new_row = []

        for row in matrix:
            new_row.append(row[i])

        transposed.append(new_row)

    return transposed

def transpose_v2(matrix: list[list[int]]) -> list[list[int]]:
    if not matrix:
        return []

    columns = len(matrix[0])

    if any(len(row) != columns for row in matrix):
        raise ValueError("Matrix must be rectangular")

    return [list(column) for column in zip(*matrix)]

def main() -> None:
    matrix = [[1, 2, 3], [4, 5, 6]]

    try:
        print(f"Trasnposed: {transpose(matrix)}")
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()

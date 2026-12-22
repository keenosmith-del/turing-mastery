# A04 | Count islands in a matrix

from collections import deque


def count_islands(grid: list[list[int]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    columns = len(grid[0])

    visited = set()
    islands = 0

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up  # Down  # Left  # Right

    for row in range(rows):
        for column in range(columns):

            if grid[row][column] == 0:
                continue

            if (row, column) in visited:
                continue

            islands += 1

            queue = deque([(row, column)])
            visited.add(row, column)

            while queue:
                current_row, current_column = queue.popleft()

                for row_offset, column_offset in directions:
                    next_row = current_row + row_offset
                    next_column = current_column + column_offset

                    if not (0 <= next_row < rows):
                        continue

                    if not (0 <= next_column < columns):
                        continue

                    if grid[next_row][next_column] == 0:
                        continue

                    visited.add((next_row, next_column))
                    queue.append((next_row, next_column))

    return islands


def main() -> None:
    grid = [[1, 1, 0], [0, 1, 0], [1, 0, 1]]

    print(count_islands(grid))
    print(count_islands([[1, 1], [1, 1]]))
    print(count_islands([[0, 0], [0, 0]]))
    print(count_islands([[1, 0], [0, 1]]))


if __name__ == "__main__":
    main()

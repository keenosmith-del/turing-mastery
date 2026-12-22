# A05 | Shortest path through a grid

from collections import deque

def shortest_grid(grid: list[list[int]]) -> int:
    rows = len(grid)
    columns = len(grid[0])

    if grid[0][0] == 1:
        return -1

    if grid[rows - 1][columns - 1] == 1:
        return -1

    directions = [
        (-1, 0), # Up
        (1, 0), # Down
        (0, -1), # Left
        (0, 1) # Right
    ]

    queue = deque([0, 0, 0])
    visited = {(0, 0)}

    while queue:
        row, column, distance = queue.popleft()

        if row == rows - 1 and column == columns - 1:
            return distance

        for row_offset, column_offset in directions:
            next_row = row + row_offset
            next_column = column + column_offset

            if not (0 <= next_row < rows):
                continue

            if not (0 <= next_column < columns):
                continue

            if grid[next_row][next_column] == 1:
                continue

            if (next_row, next_column) in visited:
                continue

            visited.add((next_row, next_column))

            queue.append((next_row, next_column, distance + 1))

    return -1

def main() -> None:
    print(shortest_grid([[0, 1], [0, 0]]))
    print(shortest_grid([[0]]))
    print(shortest_grid([[1]]))
    print(shortest_grid([[0, 1], [1, 0]]))
    print(shortest_grid([[0, 0], [0, 0]]))

if __name__ == "__main__":
    main()

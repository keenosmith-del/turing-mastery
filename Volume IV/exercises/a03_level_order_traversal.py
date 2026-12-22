# A03 | Binary tree level-order traversal

from __future__ import annotations
from collections import deque


class Node:
    def __init__(
        self, value: int, left: Node | None = None, right: Node | None = None
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


def levels(root: Node | None) -> list[list[int]]:
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        level = []
        level_size = len(queue)

        for _ in range(level_size):
            node = queue.popleft()

            level.append(node.value)

            if node.left is not None:
                queue.append(node.left)

            if node.right is not None:
                queue.append(node.right)

        result.append(level)

    return result


def main() -> None:
    root = Node(1, Node(2), Node(3, Node(4)))

    print(levels(root))
    print(levels(Node(10)))
    print(levels(None))


if __name__ == "__main__":
    main()

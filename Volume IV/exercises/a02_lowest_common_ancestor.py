# A02 | Lowest common ancestor in a binary tree
from __future__ import annotations


class Node:
    def __init__(
        self, value: int, left: Node | None = None, right: Node | None = None
    ) -> None:
        self.value = value
        self.left = left
        self.right = right


def lca(root: Node, p: Node, q: Node) -> Node | None:
    parents = {root: None}
    stack = [root]

    while p not in parents or q not in parents:
        current = stack.pop()

        if current.left is not None:
            parents[current.left] = current
            stack.append(current.left)

        if current.right is not None:
            parents[current.right] = current
            stack.append(current.right)

    ancestors = set()

    current = p

    while current is not None:
        if current in ancestors:
            return current

        current = parents[current]

    return None


def main() -> None:
    root = Node(
        3, Node(5, Node(6), Node(2, Node(7), Node(4))), Node(1, Node(0), Node(8))
    )

    print(lca(root, root.left, root.right).value)
    print(lca(root, root.left.left, root.left.right.right).value)
    print(lca(root, root.left, root.left.right.right).value)


if __name__ == "__main__":
    main()

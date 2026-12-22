# A01 | Validate a binary search tree

from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Node:
    value: int
    left: Node | None = None
    right: Node | None = None

def is_bst(root: Node | None) -> bool:
    def validate(
        node: Node | None,
        lower: int | None,
        upper: int | None
    ) -> bool:
        if node is None:
            return True

        if lower is not None and node.value <= lower:
            return False

        if upper is not None and node.value >= upper:
            return False

        return (
            validate(node.left, lower, node.value) and validate(node.right, node.value, upper)
        )

    return validate(root, None, None)

def main() -> None:
    valid_tree = Node(5, Node(3), Node(7))
    invalid_tree = Node(5, Node(3, None, Node(6)))
    duplicate_tree = Node(5, Node(5), Node(7))

    print(is_bst(valid_tree))
    print(is_bst(invalid_tree))
    print(is_bst(duplicate_tree))
    print(is_bst(None))

if __name__ == "__main__":
        main()

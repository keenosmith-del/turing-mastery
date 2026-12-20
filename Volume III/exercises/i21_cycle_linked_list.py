# I21 | Detect a cycle in a linked list

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def has_cycle(head) -> bool:
    slow = fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False

def main():
    node_a = Node("A")
    node_b = Node("B")
    node_c = Node("C")

    node_a.next = node_b
    node_b.next = node_c

    print(f"Has cycle: {has_cycle(node_a)}")

    node_c.next = node_b

    print(f"Has cycle: {has_cycle(node_a)}")

if __name__ == "__main__":
    main()

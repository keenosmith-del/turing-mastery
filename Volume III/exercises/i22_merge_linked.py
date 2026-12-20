# I22 | Merge two sorted linked lists

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def merge_lists(a, b):
    dummy = Node(None)
    tail = dummy

    while a is not None and b is not None:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next

        tail = tail.next

    tail.next = a if a is not None else b

    return dummy.next

def print_list(head):
    current = head

    while current is not None:
        print(current.value, end= " -> ")
        current = current.next

    print("None")

def main():
    a = Node(1, Node(3))
    b = Node(2, Node(4))

    merged = merge_lists(a, b)

    print_list(merged)

if __name__ == "__main__":
    main()

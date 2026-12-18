# I07 | Reverse a singly linked list
# Define Node(value, next=None)

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

def reverse_list(head):
    previous = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous

def print_list(head):
    current = head

    while current is not None:
        print(current.value, end="->")
        current = current.next

    print("None")

def main():
    head = Node(1, Node(2, Node(3)))

    print("Original:")
    print_list(head)

    head = reverse_list(head)

    print("Reversed:")
    print_list(head)

if __name__ == "__main__":
    main()

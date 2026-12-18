# I06 | Implement a stack using queues
# Make queue (FIFO ) behave like a stack (LIFO)

from collections import deque

class QueueStack:
    def __init__(self) -> None:
        self.queue = deque()

    def push(self, value: int) -> None:
        self.queue.append(value)

    def pop(self) -> int:
        if not self.queue:
            raise IndexError("Stack is empty")

        for i in range(len(self.queue) - 1):
            value = self.queue.popleft()
            self.queue.append(value)

        return self.queue.popleft()

    def peek(self) -> int:
        value = self.pop()
        self.push(value)

        return value

def main() -> None:
    stack = QueueStack()

    stack.push(1)
    stack.push(2)

    print(f"Peek: {stack.peek()}")
    print(f"Pop: {stack.pop()}")
    print(f"Pop: {stack.pop()}")

if __name__ == "__main__":
    main()

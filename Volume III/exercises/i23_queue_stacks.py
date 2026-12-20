# I23 | Implement a queue using stacks

class StackQueue:
    def __init__(self):
        self.incoming = []
        self.outgoing = []

    def enqueue(self, value):
        self.incoming.append(value)

    def _prepare_outgoing(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())

    def dequeue(self):
        self._prepare_outgoing()

        if not self.outgoing:
            raise IndexError("Queue is empty")

        return self.outgoing.pop()

    def peek(self):
        self._prepare_outgoing()

        if not self.outgoing:
            raise IndexError("Queue is empty")

        return self.outgoing[-1]

def main():
    queue = StackQueue()

    queue.enqueue(1)
    queue.enqueue(2)

    print(f"Dequeue: {queue.dequeue()}")
    print(f"Peek: {queue.peek()}")

if __name__ == "__main__":
    main()

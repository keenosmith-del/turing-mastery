# I24 | Implement a minimum stack

class MinStack:
    def __init__(self):
        self.stack = []

    def push(self, value: int):
        minimum = min(value, self.stack[-1][-1]) if self.stack else value
        self.stack.append(value, minimum)

    def pop(self):
        return self.stack.pop()[0]

    def peek(self):
        return self.stack[-1][0]

    def minimum(self):
        return self.stack[-1][1]

def main():
    stack = MinStack()

    stack.push(3)
    stack.push(1)
    stack.push(1)

    print(f"Pop: {stack.pop()}")
    print(f"Minimum: {stack.minimum()}")
    print(f"Peek: {stack.peek()}")

if __name__ == "__main__":
    main()

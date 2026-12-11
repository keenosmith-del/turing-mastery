# F07 | Generate Fibonacci sequence


# Approach 1:
def fibonacci_v1(n: int) -> list[int]:
    if n < 0:
        raise ValueError("Number cannot be negative")

    fib = []
    a = 0
    b = 1

    for _ in range(n):
        fib.append(a)
        a = b
        b = a + b

    return fib


# Approach 2:
def fibonacci(n: int) -> list[int]:
    if n < 0:
        raise ValueError("Number cannot be negative")

    if n == 0:
        return []

    if n == 1:
        return [0]

    fib = [0, 1]

    for i in range(2, n):
        next_number = fib[i - 1] + fib[i - 2]
        fib.append(next_number)

    return fib


def main() -> None:
    n = int(input("Enter number: "))

    try:
        print(f"Fibonacci sequence: {fibonacci_v1(n)}")
    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

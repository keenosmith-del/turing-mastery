# F02 | Largest of three
# Run directly: python3 exercises/f02_largest_number.py
# Run as module: python3 -m exercises.f02_largest_number
# if in venv "python" can also be used

from functools import reduce

# Approach 1: my bad implementation
def largest_number_v1(a: int, b: int, c: int) -> int:
    largest = a

    if b > largest:
        largest = b

        if c > largest:
            largest = c
    elif c > largest:
        largest = c

    return largest

# Approach 2: Independent consitional statements
def largest_number_v2(a: int, b: int, c: int) -> int:
    largest = a

    if b > largest:
        largest = b

    if c > largest:
        largest = c

    return largest

# Approach 3: Compound conditionals
def largest_number_v3(a: int, b: int, c: int) -> int:
    if a >= b and a >= c:
        return a

    if b >= a and b >= c:
        return b

    return c

# Approach 4: Conditional expressions
def largest_number_v4(a: int, b: int, c: int) -> int:
    largest = a if a >= b else b

    return largest if largest >= c else c

# Approach 5: Iteractive implementation
def largest_number_v5(a: int, b: int, c: int) -> int:
    largest = a

    for number in (b, c):
        if number > largest:
            largest = number

    return largest

# Approach 6: Built-in max
def largest_number_v6(a: int, b: int, c: int) -> int:
    return max(a, b, c)

# Approach 7: Sorting
def largest_number_v7(a: int, b: int, c: int) -> int:
    return sorted((a, b, c))[-1]

# Approach 8: Functional reduction
def largest_number_v8(a: int, b: int, c: int) -> int:
    return reduce(
        lambda x, y: x if x >= y else y,
        (a, b, c)
    )

# Manual execution
def main() -> None:
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    c = int(input("Enter third integer: "))

    implementations = [
        largest_number_v1,
        largest_number_v2,
        largest_number_v3,
        largest_number_v4,
        largest_number_v5,
        largest_number_v6,
        largest_number_v7,
        largest_number_v8,
    ]

    print(f"\nInput: {a}, {b}, {c}\n")

    for implementation in implementations:
        result = implementation(a, b, c)

        print(f"{implementation.__name__}: {result}")

# Entry point
if __name__ == "__main__":
    main()


# F01 | Even or Odd
# See notes.md

# Approach 1: Traditional conditional statement
def even_or_odd_v1(number: int) -> str:
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Approach 2: Early return
def even_or_odd_v2(number: int) -> str:
    if number % 2 == 0:
        return "Even"

    return "Odd"

# Approach 3: Conditional expression
def even_or_odd_v3(number: int) -> str:
    return "Even" if number % 2 == 0 else "Odd"

# Approach 4: Truthiness evaluation
def even_or_odd_v4(number: int) -> str:
    return "Odd" if number % 2 else "Even"

# Approach 5: Bitwise AND
def even_or_odd_v5(number: int) -> str:
    return "Odd" if number & 1 else "Even"

# Approach 6: divmod
def even_or_odd_v6(number: int) -> str:
    _, remainder = divmod(number, 2)

    return "Even" if remainder == 0 else "Odd"

# Approach 7: Integer floor division
def even_or_odd_v7(number: int) -> str:
    return "Even" if (number // 2) * 2 == number else "Odd"

# Approach 8: Tuple indexing
def even_or_odd_v8(number: int) -> str:
    return("Even", "Odd")[number % 2]

# Approach 9: Dictionary lookup
def even_or_odd_v9(number: int) -> str:
    labels = {
        0: "Even",
        1: "Odd"
    }

    return labels[number % 2]

# Approach 10: Structured pattern matching
def even_or_odd_v10(number: int) -> str:
    match number % 2:
        case 0:
            return "Even"
        case 1:
            return "Odd"

# test
def main() -> None:
    # number = 7
    number = int(input("Enter integer: "))

    implementations = [
        even_or_odd_v1,
        even_or_odd_v2,
        even_or_odd_v3,
        even_or_odd_v4,
        even_or_odd_v5,
        even_or_odd_v6,
        even_or_odd_v7,
        even_or_odd_v8,
        even_or_odd_v9,
        even_or_odd_v10,
    ]

    for implementation in implementations:
        result = implementation(number)
        print(f"{implementation.__name__}: {result}")

if __name__ == "__main__":
    main()



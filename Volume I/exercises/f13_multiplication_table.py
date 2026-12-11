# F13 | Generate a multiplication table
# Generate n x n matrix
# Run python3 exercises/f13_multiplication_table.py

def multiplication_table(n: int) -> list[list[int]]:
    if n <= 0:
        return []

    table = []

    for i in range(1, n + 1):
        row = []

        for j in range(1, n + 1):
            product = i * j
            row.append(product)

        table.append(row)

    return table

def main() -> None:
    number = int(input("Enter number: "))

    print(f"Multiplication table: {multiplication_table(number)}")

if __name__ == "__main__":
    main()



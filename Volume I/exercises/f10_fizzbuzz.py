# F10 | Implement FizzBuzz
# Run python3 exercises/f10_fizzbuzz.py

def fizzbuzz(n: int) -> list[str]:
    sequence = []

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            sequence.append("FizzBuzz")
        elif i % 3 == 0:
            sequence.append("Fizz")
        elif i % 5 == 0:
            sequence.append("Buzz")
        else:
            sequence.append(str(i))

    return sequence


def main() -> None:
    n = int(input("Enter range: "))

    print(f"Sequence: {fizzbuzz(n)}")


if __name__ == "__main__":
    main()



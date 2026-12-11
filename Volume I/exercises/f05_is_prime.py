# F05 | Determine whether a number is a prime

def is_prime(number: int) -> bool:
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True

def main() -> None:
    number = int(input("Enter number: "))

    if (is_prime(number)):
        print(f"{number} is a prime number")
    else:
        print(f"{number} is not a prime number")

if __name__ == "__main__":
    main()

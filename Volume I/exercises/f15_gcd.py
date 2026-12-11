# F15 | Greatest common divisor
# Return the non-negative greatest common divisor of two integers
# Run python3 exercises/f15_gcd.py


# Approach 1: Doesn't take negatives into account (-12, 8) should return 4
def gcd_v1(a: int, b: int) -> int:
    if a == 0 and b == 0:
        return 0

    if a == 0 and b != 0:
        return b

    if b == 0 and a != 0:
        return a

    divisors_a = [i for i in range(1, a + 1) if a % i == 0]
    divisors_b = [i for i in range(1, b + 1) if b % i == 0]

    highest_common = max(set(divisors_a) & set(divisors_b), default=None)

    return highest_common

# Approach 2: Euclidean algorithm
def gcd_v2(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)

    while b != 0:
        remainder = a % b
        a = b
        b = remainder

    return a

def main() -> None:
    num_a = int(input("Enter first number: "))
    num_b = int(input("Enter second number: "))

    print(f"Highest common divisor v1: {gcd_v1(num_a, num_b)}")
    print(f"Highest common divisor v2: {gcd_v2(num_a, num_b)}")


if __name__ == "__main__":
    main()

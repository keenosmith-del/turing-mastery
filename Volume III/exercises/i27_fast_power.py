# I27 | Exponentiation by squaring


def fast_power(base: float, exponent: int) -> float:
    result = 1.0
    
    for _ in range(abs(exponent)):
        result *= base

    if exponent < 0:
        return 1 / result

    return result


def main():
    print(fast_power(2, 10))
    print(fast_power(2, -3))
    print(fast_power(0, 0))


if __name__ == "__main__":
    main()

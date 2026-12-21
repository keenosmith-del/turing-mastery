# I40 | Design and test a bounded withdrawal


def withdraw(balance: int, amount: int) -> int:
    if balance < 0:
        raise ValueError("Balance cannot be negative")

    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount


def main():
    print(f"New balance: {withdraw(1000, 300)}")
    print(f"New balance: {withdraw(1000, 1000)}")

    try:
        withdraw(100, 101)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()

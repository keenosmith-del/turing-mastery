# I33 | Immutable transaction records
# frozen dataclass Transaction

from dataclasses import dataclass

@dataclass(frozen=True)
class Transaction:
    id: str
    amount: int

def net_amount(records: list[Transaction]) -> int:
    amounts = {}

    for record in records:
        existing = amounts.setdefault(record.id, record.amount)

        if existing != record.amount:
            raise ValueError(f"Conflicting transaction: {record.id}")

    return sum(amounts.values())

def main():
    records = [
        Transaction("a", 100),
        Transaction("a", 100),
        Transaction("b", -20)
    ]

    print(f"Net amount: {net_amount(records)} cents")

if __name__ == "__main__":
    main()

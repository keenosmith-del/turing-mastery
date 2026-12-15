# B10 | Aggregate transactions from JSON
# Run python3 exercises/b10_json_transaction_totals.py

import json


def transaction_totals(raw: str) -> dict[str, int]:
    transactions = json.loads(raw)
    totals = {}

    for transaction in transactions:
        category = transaction["category"]
        amount = transaction["amount"]

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount

    return totals


def main() -> None:
    raw = """
    [
        {"category": "food", "amount": 100},
        {"category": "transport", "amount": 250},
        {"category": "food", "amount": -20},
        {"category": "entertainment", "amount": 300},
        {"category": "transport", "amount": 50}
        ]
        """

    print(f"Transaction totals: {transaction_totals(raw)}")

if __name__ == "__main__":
    main()


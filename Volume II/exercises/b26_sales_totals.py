# B26 | Summarise CSV Sales records

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

def sales_totals(path: str) -> dict[str, int]:
    totals = {}
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            product = row["product"]
            amount = int(row["quantity"]) * int(row["unit_price_cents"])
            totals[product] = totals.get(product, 0) + amount

    return totals

def main() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "sales.csv"
        path.write_text("product,quantity,unit_price_cents\npen,2,150\npen,1,200\nbook,3,1000\n", encoding="utf-8")

        print(f"Totals: {sales_totals(str(path))}")

if __name__ == "__main__":
    main()

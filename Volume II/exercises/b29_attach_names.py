# B29 | Join records using a lookup dictionary

def attach_names(orders: list[dict], customers: dict[int, str]) -> list[dict]:
    result = []

    for order in orders:
        new_order = order.copy()
        customer_id = order["customer_id"]

        if customer_id in customers:
            new_order["customer_name"] = customers[customer_id]
        else:
            new_order["customer_name"] = None

        result.append(new_order)

    return result

def main() -> None:
    orders = [
        {"id": 1, "customer_id": 7},
        {"id": 2, "customer_id": 8},
        {"id": 3, "customer_id": 9}
    ]

    customers = {
        7: "Amy",
        8: "Ben"
    }

    print(attach_names(orders, customers))

if __name__ == "__main__":
    main()

# B20 | Partition numbers by parity
# Run python3 exercises/b20_partition_parity.py

def partition_parity(values: list[int]) -> tuple[list[int], list[int]]:
    even_list = []
    odd_list = []

    for value in values:
        if value % 2 == 0:
            even_list.append(value)
        else:
            odd_list.append(value)

    result = []
    result.append(even_list)
    result.append(odd_list)

    return result

def main() -> None:
    values = [2, 2, 6, 4, 0]

    print(f"Partitioned by parity: {partition_parity(values)}")

if __name__ == "__main__":
    main()


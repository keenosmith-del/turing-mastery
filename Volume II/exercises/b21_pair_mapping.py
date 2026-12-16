# B21 Combine parallel lists into a dictionary
# Run python3 exercises/b21_pair_mapping.py

def pair_mapping(keys: list[str], values: list[int]):
    if len(keys) != len(values):
        raise ValueError("Unequal lengths")

    my_dict = {}
    i = 0

    for key in keys:
        if key in my_dict:
            raise ValueError("Duplicate keys")

        my_dict[key] = values[i]
        i += 1

    return my_dict

def main() -> None:
    keys = ["a", "b", "a"]
    values = [10, 20, 30]

    try:
        print(f"Pair mapping: {pair_mapping(keys, values)}")
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()

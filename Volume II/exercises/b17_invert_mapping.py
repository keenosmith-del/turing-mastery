# B17 | Implement a dictionary with duplicate values
# Run python3 exercises/b17_invert_mapping.py

def invert_mapping(mapping: dict[str, str]) -> dict[str, list[str]]:
    new_mapping = {}

    for key, value in mapping.items():
        new_mapping.setdefault(value, []).append(key)

    return new_mapping

def main() -> None:
    mapping = {"a": "x", "b": "y", "c": "x"}

    print(f"Invert maping: {invert_mapping(mapping)}")

if __name__ == "__main__":
    main()

# B05 | Merge dictionaries with conflict resolution
# {"a": 2, "b": 4} and {"a": 3, "c": 1} -> {"a": 5, "b": 4, "c": 1}

from collections import Counter

# Approach 1: Incorrect. Does not account for negatives. Example: {"a": 5, "b": -2} and {"a": -5, "c": 3} -> {"c": 3}
def merge_totals_v1(left: dict[str, int], right: dict[str, int]) -> dict[str, int]:
    return dict(Counter(left) + Counter(right))

# Apprach 2:
def merge_totals_v2(left: dict[str, int], right: dict[str, int]) -> dict[str, int]:
    merged = left.copy()

    for key, value in right.items():
        merged[key] = merged.get(key, 0) + value

    return merged

def main() -> None:
    dict_1 = {"a": 2, "b": 4}
    dict_2 = {"a": 3, "c": 1}

    print(f"Merged: {merge_totals_v1(dict_1, dict_2)}")

if __name__ == "__main__":
    main()



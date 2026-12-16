# B18 | Compare two lists as multisets

def same_multiset(left: list[int], right: list[int]) -> bool:
    left.sort()
    right.sort()

    return left == right

def main() -> None:
    left = [1, 1, 1]
    right = [1, 1, 1, 1]

    print(f"Lists the same: {same_multiset(left, right)}")

if __name__ == "__main__":
    main()



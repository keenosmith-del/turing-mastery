# B11 | Find common elements in order


# Approach 1
def common_elements(left: list[int], right: list[int]) -> list[int]:
    seen = set()
    combined = []

    for item in left:
        if item not in seen:
            seen.add(item)

            if item in right:
                combined.append(item)

    return combined


# Approach 2:
def common_elements_v2(left: list[int], right: list[int]) -> list[int]:
    right_set = set(right)
    seen = set()
    combined = []

    for item in left:
        if item in right_set and item not in seen:
            combined.append(item)
            seen.add(item)

    return combined


def main() -> None:
    left = [4, 2, 4, 1, 3]
    right = [3, 4, 2]

    print(f"Combined common elements: {common_elements(left, right)}")


if __name__ == "__main__":
    main()

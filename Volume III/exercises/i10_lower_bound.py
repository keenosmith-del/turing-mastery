# I10 | Lower bound and insertion index


def lower_bound(nums: list[int], target: int) -> int:
    left, right = 0, len(nums)

    while left < right:
        mid = (left + right) // 2

        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid

    return left


def main():
    nums = [1, 2, 2, 4]
    target = 2

    print(f"Insertion index: {lower_bound(nums, target)}")


if __name__ == "__main__":
    main()

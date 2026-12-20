# I20 | Find a missing value using XOR


def missing_value(nums: list[int]) -> int:
    if not nums:
        return 0

    for i in range(len(nums) + 1):
        if i not in nums:
            return i


# XOR intuitive
def missing_value_v2(nums: list[int]) -> int:
    expected = 0
    actual = 0

    for i in range(len(nums) + 1):
        expected ^= i

    for num in nums:
        actual ^= num

    return expected ^ num


# XOR Senior
def missing_value_v3(nums: list[int]) -> int:
    missing = len(nums)

    for i, num in enumerate(nums):
        missing ^= i ^ num

    return missing


# XOR not required
def missing_value_v4(nums: list[int]) -> int:
    expected = sum(range(len(nums) + 1))
    actual = sum(nums)

    return expected - actual


def main():
    nums = [0, 1]
    print(f"Missing: {missing_value(nums)}")


if __name__ == "__main__":
    main()

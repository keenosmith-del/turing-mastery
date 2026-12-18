# I08 | Maximum subarray sum

def max_subarray(nums: list[int]) -> int:
    if not nums:
        raise ValueError("List cannot be empty")

    current_sum = maximum_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        maximum_sum = max(maximum_sum, current_sum)

    return maximum_sum

def main():
    nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

    print(f"Maximum subarray sum: {max_subarray(nums)}")

if __name__ == "__main__":
    main()


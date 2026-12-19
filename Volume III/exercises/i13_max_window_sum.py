# I13 | Maximum sum of a fixed-size window

def max_window_sum(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid window size")

    window_sum = sum(nums[:k])
    maximum_sum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        maximum_sum = max(maximum_sum, window_sum)

    return maximum_sum

def main():
    nums = [2, 1, 5, 1, 3, 2]
    k = 3

    print(f"Maximum window sum: {max_window_sum(nums, k)}")

if __name__ == "__main__":
    main()

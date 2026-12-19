# Minimum-length subarray meeting a threshold

def min_length(nums: list[int], target: int) -> int:
    left = 0
    window_sum = 0
    minimum_length = float("inf")

    for right, num in enumerate(nums):
        window_sum += num

        while window_sum >= target:
            minimum_length = min(minimum_length, right - left + 1)

            window_sum -= nums[left]
            left += 1

    return 0 if minimum_length == float("inf") else minimum_length

def main():
    nums = [2, 3, 1, 2, 4, 3]
    target = 7

    print(f"Minimum subarray length: {min_length(nums, target)}")

if __name__ == "__main__":
    main()

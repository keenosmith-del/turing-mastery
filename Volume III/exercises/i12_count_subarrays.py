# I12 | Count subarrays with a target sum

def count_subarray(nums: list[int], target: int) -> int:
    frequencies = {0: 1}
    current_sum = 0
    count = 0

    for num in nums:
        current_sum += num
        complement = current_sum - target

        count += frequencies.get(complement, 0)
        frequencies[current_sum] = frequencies.get(current_sum, 0) + 1

    return count

def main():
    nums = [1, -1, 0]
    target = 0

    print(f"Matching subarrays: {count_subarray(nums, target)}")

if __name__ == "__main__":
    main()

# I17 | Find the majority element

def majority_element(nums: list[int]) -> int | None:
    threshold = len(nums) // 2

    for num in nums:
        if nums.count(num) > threshold:
            return num

    return None

def main():
    nums = [2, 2, 1, 2, 4]
    print(f"Majority element: {majority_element(nums)}")

if __name__ == "__main__":
    main()

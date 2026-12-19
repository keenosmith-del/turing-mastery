# I09 | Binary search
# Run python3 exercises/i09_binary_search.py

def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) -1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return - 1

def main():
    nums = [1, 3, 5, 7, 9]
    target = 7

    print(f"Index: {binary_search(nums, target)}")

if __name__ == "__main__":
    main()


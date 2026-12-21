# I30 | Implement merge sort divide-and-conquer

# Senior
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            i += 1

    result.append(left[i:])
    result.append(right[j:])

    return result

def merge_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums.copy()

    mid = len(nums) // 2

    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    return merge(left, right)


# manual op
def merge_sort_v2(nums: list[int]) -> list[int]:
    if not nums:
        return []

    groups = []

    for num in nums:
        groups.append([num])

    while len(groups) > 1:
        merged_groups = []

        for i in range(0, len(groups), 2):
            if i + 1 < len(groups):
                merged = merge(groups[i], groups[i + 1])
                merged_groups.append(merged)
            else:
                merged_groups.append(groups[i])

        groups = merged_groups

    return groups[0]

def main():
    print(f"Sorted {merge_sort([5, 1, 4, 2, 2])}")

if __name__ == "__main__":
    main()


# I31 | Find the kth largest element
# use heap
import heapq

# Senior heap
def kth_largest_v2(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")

    heap = nums[:k]
    heapq.heapify(heap)

    for i in range(k, len(nums)):
        if nums[i] > heap[0]:
            heapq.heapreplace(heap, nums[i])

    return heap[0]

# manual op heap
def kth_largest_v3(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")

    heap = []

    for num in nums:
        if len(heap < k):
            heapq.heappush(heap, num)

        elif num > heap[0]:
            heapq.heappop(heap)
            heapq.heppush(heap, num)

    return heap[0]

# mine w/o hep requirement
def kth_largest(nums: list[int], k: int) -> int:
    if not 1 <= k <= len(nums):
        raise ValueError("Invalid k")

    numbers = sorted(nums, reverse=True)
    return numbers[k - 1]

def main():
    try:
        print(kth_largest([4, 4, 1], 5))
    except ValueError as e:
        print(f"ValueError: {e}")

if __name__ == "__main__":
    main()

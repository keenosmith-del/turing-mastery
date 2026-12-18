# I01 | Two Sum

def two_sum(nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

    return []

def main() -> None:
    nums = [2, 3, 4, 6, 7, 9]
    target = 12

    print(f"Indices: {two_sum(nums, target)}")

if __name__ == "__main__":
    main()

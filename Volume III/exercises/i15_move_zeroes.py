# I15 | Move zeroes in place


def move_zeroes(nums: list[int]) -> None:
    count = 0

    while 0 in nums:
        nums.remove(0)
        count += 1

    for j in range(count):
        nums.append(0)

def move_zeroes_v2(nums: list[int]) -> None:
    write = 0

    for read, num in enumerate(nums):
        if num != 0:
            nums[write], nums[read] = nums[read], nums[write]
            write += 1

def main():
    nums = [0, 1, 0, 3, 12]
    move_zeroes(nums)
    print(nums)


if __name__ == "__main__":
    main()

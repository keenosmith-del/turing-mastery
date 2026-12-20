# I19 | Longest consecutive sequence

def longest_consecutive(nums: list[int]) -> int:
    if not nums:
        return 0

    unique = sorted(set(nums))

    count = 1
    longest = 1

    for i in range(len(unique) - 1):

        if unique[i] + 1 == unique[i + 1]:
            count += 1

            if count > longest:
                    longest = count
        else:
            count = 1

    return longest

def longest_consecutive_v2(nums: list[int]) -> int:
    numbers = set(nums)
    longest = 0

    for num in numbers:
        if num - 1 not in numbers:
            current = num
            length = 1

            while current + 1 in numbers:
                current += 1
                length += 1

            longest = max(longest, length)

    return longest

def main():
    nums = []
    print(f"Longest sequence: {longest_consecutive(nums)}")

if __name__ == "__main__":
    main()

# I29 | Generate all permutations


# Senior
def permutations(nums: list[int]) -> list[list[int]]:
    result = []
    values = nums.copy()

    def backtrack(start):
        if start == len(values):
            result.append(values.copy())
            return

        for i in range(start, len(values)):
            values[start], values[i] = values[i], values[start]

            backtrack(start + 1)

            values[start], values[i] = values[i], values[start]

    backtrack(0)

    return result


# Manual op
def permutations_v2(nums: list[int]) -> list[list[int]]:
    result = [[]]

    for num in nums:
        new_result = []

        for arrangement in result:
            for i in range(len(arrangement) + 1):
                new_permutation = arrangement.copy()
                new_permutation.insert(i, num)

                new_result.append(new_permutation)

        result = new_result

    return result


def main():
    nums = [1, 2, 3]
    print(permutations(nums))


if __name__ == "__main__":
    main()

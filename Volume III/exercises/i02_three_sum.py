# I03 | Three sum

def three_sum(nums: list[int]) -> list[list[int]]:
    result = []
    numbers = sorted(nums)

    for i in range(len(numbers)):
        for j in range(1 + 1, len(numbers)):
            for k in range(j + 1, len(numbers)):
                a, b, c = numbers[i], numbers[j], numbers[k]

                if a + b + c == 0:
                    triplet = [a, b, c]

                    if triplet not in result:
                        result.append(triplet)

    return result

def main() -> None:
    nums = [-1, 0, 1, 2, -1, -4]
    print(three_sum(nums))

if __name__ == "__main__":
    main()

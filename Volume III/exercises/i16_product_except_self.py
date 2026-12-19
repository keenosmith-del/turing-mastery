# I16 | Product of an array except self

def product_except_self(nums: list[int]) -> list[int]:
    result = []

    for i in range(len(nums)):
        product = 1
        for j in range(len(nums)):
            if j != i:
                product *= nums[j]

        result.append(product)

    return result

def product_except_self_v2(nums: list[int]) -> list[int]:
    result = [1] * len(nums)

    prefix = 1

    for i, num in enumerate(nums):
        result[i] = prefix
        prefix *= num

    suffix = 1

    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]

    return result

def main() -> None:
    nums = [1, 2, 3, 4]
    print(f"Products array: {product_except_self(nums)}")

if __name__ == "__main__":
    main()

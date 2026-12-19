# I11 | Range sum queries using prefux sums

class RangeSum:
    def __init__(self, nums):
        self.prefix = [0]

        for num in nums:
            self.prefix.append(self.prefix[-1] + num)

    def query(self, left, right):
        return self.prefix[right + 1] - self.prefix[left]

def main():
    range_sum = RangeSum([2, -1, 4, 3])

    print(range_sum.query(1, 3))
    print(range_sum.query(0, 2))
    print(range_sum.query(0, 3))

if __name__ == "__main__":
    main()

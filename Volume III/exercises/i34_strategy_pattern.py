# I34 | Strategy pattern for delivery pricing

from typing import Protocol

class Pricing(Protocol):
    def cost(self, weight: int) -> int:
        ...

class FlatRate:
    def __init__(self, fee):
        self.fee = fee

    def cost(self, weight: int) -> int:
        return self.fee

class PerUnit:
    def __init__(self, rate):
        self.rate = rate

    def cost(self, weight: int) -> int:
        return weight * self.rate

def quote(strategy: Pricing, weights: list[int]) -> int:
    return sum(strategy.cost(weight) for weight in weights)

def main():
    weights = [2, 3]

    print(f"Flat rate: {quote(FlatRate(100), weights)} cents")
    print(f"Per unit: {quote(PerUnit(50), weights)} cents")

if __name__ == "__main__":
    main()

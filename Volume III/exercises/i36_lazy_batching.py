# I36 | Lazy batching of an iterable
from itertools import islice

def batched(items, size: int):
    if size <= 0:
        raise ValueError("Batch size must be positive")

    iterator = iter(items)

    while True:
        batch = tuple(islice(iterator, size))

        if not batch:
            break

        yield batch

def main():
    items = iter([1, 2, 3, 4, 5])
    print(list(batched(items, 2)))

if __name__ == "__main__":
    main()

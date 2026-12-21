# I38 | Memoise a pure function
from functools import wraps

# Senior
def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(arg):
        if arg not in cache:
            cache[arg] = func(arg)

        return cache[arg]

    return wrapper

@memoize
def square(number):
    return number * number

# Manual op
def memoize(func):
    cache = {}

    @wraps(func)
    def wrapper(arg):
        if arg in cache:
            return cache[arg]

        result = func(arg)
        cache[arg] = result

        return result

    return wrapper

def main():
    print(square(4))
    print(square(4))
    print(square(5))

if __name__ == "__main__":
    main()

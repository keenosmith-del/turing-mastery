# I35 | Implement a custom iterator

class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1

        return value

def main():
    countdown = Countdown(3)

    print(list(countdown))
    print(list(countdown))

    print(list(Countdown(0)))

if __name__ == "__main__":
    main()

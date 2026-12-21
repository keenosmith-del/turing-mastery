# I26 | Daily temperatures

def daily_temperatures(temps: list[int]) -> list[int]:
    result = []
    idx = -1

    for temp in temps:
        count = 0
        idx += 1

        for i in range(idx, len(temps)):
            if temps[i] > temp:
                result.append(count)
                break
            elif i == len(temps) - 1:
                result.append(0)
            else:
                count += 1

    return result

# Senior
def daily_temperatures_v2(temps: list[int]) -> list[int]:
    result = [0] * len(temps)
    stack = []

    for i, temp in enumerate(temps):
        while stack and temp > temps[stack[-1]]:
            previous = stack.pop()
            result[previous] = i - previous

        stack.append(i)

    return result

def main():
    temps = [70, 70, 75]

    print(f"Result: {daily_temperatures(temps)}")

if __name__ == "__main__":
    main()



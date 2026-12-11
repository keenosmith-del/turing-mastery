# F03 | Reverse a string

from collections import deque


# Approach 1:
# range(start, stop not including, step)
def reverse_string_v1(text: str) -> str:
    reverse = ""
    length = len(text)

    for i in range(length - 1, -1, -1):
        reverse += text[i]

    return reverse


# Approach 2: string slicing
# sequence[start:stop:step]
# text = "keeno"
# text[:] = "keeno"
# text[1:] = "eeno"
# text[:3] = "kee"
# text[::2] = "keo"
# text[::-1] = "oneek"
# text[::-2] = "oek"
# text[-2:] = "no"
# text[1:4][::-1] = "nee"
def reverse_string_v2(text: str) -> str:
    return text[::-1]


# Approach 3: built-in functions
# reversed() returns ['o', 'n', 'e', 'e', 'k'] that's why it must be used with join()
def reverse_string_v3(text: str) -> str:
    return "".join(reversed(text))


# Approach 4: List accumulation and join()
def reverse_string_v4(text: str) -> str:
    characters = []

    for i in range(len(text) - 1, -1, -1):
        characters.append(text[i])

    return "".join(characters)


# Approach 5: mutable list and .reverse()
# characters = list("keeno") = ['k', 'e', 'e', 'n', 'o'] then reverse and join
def reverse_string_v5(text: str) -> str:
    characters = list(text)

    characters.reverse()

    return "".join(characters)


# Appraoach 6: teo-pointer algorithm
def reverse_string_v6(text: str) -> str:
    characters = list(text)

    left = 0
    right = len(characters) - 1

    while left < right:
        characters[left], characters[right] = (
            characters[right],
            characters[left],
        )

        left += 1
        right -= 1

    return "".join(characters)


# Approach 7: double-ended queue
def reverse_string_v7(text: str) -> str:
    # deck
    # ['k'] then ['e', 'k'] then ['e', 'e', 'k'] etc
    characters = deque()

    for char in text:
        characters.appendleft(char)

    return "".join(characters)


# Approach 8: preallocated list and index mapping
def reverse_string_v8(text: str) -> str:
    length = len(text)
    characters = [""] * length

    for i, char in enumerate(text):
        # 5 - 1 - 0
        # 5 - 1 - 1
        # 5 - 1 - 2
        # 5 - 1 - 3
        # 5 - 1 - 4
        characters[length - 1 - i] = char

    return "".join(characters)


# Approach 9: recursion
def reverse_string_v9(text: str) -> str:
    if len(text) <= 1:
        return text

    return reverse_string_v9(text[1:]) + text[0]


# Manual execution
def main() -> None:
    text = input("Enter a string: ")

    implementations = [
        reverse_string_v1,
        reverse_string_v2,
        reverse_string_v3,
        reverse_string_v4,
        reverse_string_v5,
        reverse_string_v6,
        reverse_string_v7,
        reverse_string_v8,
        reverse_string_v9,
    ]

    print(f"\nOriginal string: {text}\n")

    for implementation in implementations:
        try:
            result = implementation(text)

            print(f"{implementation.__name__}: {result}")

        except RecursionError:
            print(f"{implementation.__name__}: Maximum recursion depth exceeded")


# Entry point
if __name__ == "__main__":
    main()

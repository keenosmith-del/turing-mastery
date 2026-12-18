# I03 | Validate patentheses

def valid_brackets(text: str) -> bool:
    stack = []

    for char in text:
        if char in "([{":
            stack.append(char)
        else:
            if not stack:
                return False

            opening = stack.pop()

            if char == ")" and opening != "(":
                return False

            if char == "]" and opening != "[":
                return False

            if char == "}" and opening != "{":
                return False

    return len(stack) == 0

def main() -> None:
    text = "([]{})"

    print(f"Valid: {valid_brackets(text)}")

if __name__ == "__main__":
    main()

# I25 | Evaluate reverse Polish notation
import operator


def truncate_divisions(a, b):
    quotient = abs(a) // abs(b)

    return -quotient if (a < b) != (b < 0) else quotient


# Senior implementation using truncate_divisions
def evaluate_rpn(tokens: list[str]) -> int:
    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": truncate_divisions,
    }

    stack = []

    for token in tokens:
        if token in operations:
            right = stack.pop()
            left = stack.pop()

            stack.append(operations[token](left, right))
        else:
            stack.append(int(token))

    return stack.pop()


# my style: manual op
def evaluate_rpn_v2(tokens: list[str]) -> int:
    stack = []

    for token in tokens:
        if token in ["+", "-", "*", "/"]:
            right = stack.pop()
            left = stack.pop()

            if token == "+":
                result = left + right

            elif token == "-":
                result = left - right

            elif token == "*":
                result = left * right

            else:
                result = abs(left) // abs(right)

                if left < 0 and right > 0:
                    result = -result
                elif left > 0 and right < 0:
                    result = -result

            stack.append(result)

        else:
            stack.append(int(token))

    return stack.pop()


def main():
    tokens = ["2", "1", "+", "3", "*"]

    print(f"Result: {evaluate_rpn(tokens)}")
    print(f"Result: {evaluate_rpn(['-7', '-3', '/'])}")


if __name__ == "__main__":
    main()

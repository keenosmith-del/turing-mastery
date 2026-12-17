# B23 | Encode consecutive runs of characters
# Run python3 exercises/b23_encode_runs.py

def encode_runs(text: str) -> list[tuple[str, int]]:
    if not text:
        return []

    index = 0
    current_char = text[index]
    result = []

    while index < len(text):
        temp_tuple = ()
        count = 0
        while True and index < len(text):
            if text[index] == current_char:
                count += 1
                index += 1

                if index == len(text):
                    temp_tuple += (current_char, count)

            else:
                temp_tuple += (current_char, count)
                current_char = text[index]
                break

        result.append(temp_tuple)

    return result

def main() -> None:
    text = "abababc"
    print(f"Encoded: {encode_runs(text)}")

if __name__ == "__main__":
    main()

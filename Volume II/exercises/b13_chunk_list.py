# B13 | Split a list into chunks
# Run python3 exercises/b13_chunk_list.py

# Approach 1:
def chunk_list(values: list[int], size: int) -> list[list[int]]:
    if size <= 0:
        raise ValueError("Size invalid")

    index = 0
    chunks = []

    while index < len(values):
        temp_array = []

        for i in range(size):
            if index < len(values):
                temp_array.append(values[index])
                index += 1

        chunks.append(temp_array)

    return chunks

# Approach 2:
def chunk_list_v2(values: list[int], size: int) -> list[list[int]]:
    if size <= 0:
        raise ValueError("Size must be positive")

    chunks = []

    for i in range(0, len(values), size):
        chunk = values[i: i + size]
        chunks.append(chunk)

    return chunks


def main() -> None:
    values = [1, 2, 3, 4, 5]
    size = 0

    try:
        print(f"Chunked: {chunk_list(values, size)}")
    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

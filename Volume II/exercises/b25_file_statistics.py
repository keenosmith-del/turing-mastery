# B25 Count lines, words and characters in a file
from pathlib import Path
from tempfile import TemporaryDirectory

def file_statistics(path: str) -> tuple[int, int, int]:
    lines = words = characters = 0

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            lines += 1
            words += len(line.split())
            characters += len(line)

        return lines, words, characters

def main() -> None:
    with TemporaryDirectory() as directory:
        path = Path(directory) / "sample.txt"
        path.write_text("hello world\nPython\n", encoding="utf-8")
        print(f"Output: {file_statistics(str(path))}")

if __name__ == "__main__":
    main()

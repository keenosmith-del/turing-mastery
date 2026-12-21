# I39 | Parse structured log entries
import re

def parse_log(line: str) -> dict | None:
    pattern = r"(INFO|WARN|ERROR) \[id=([0-9]{1,18})\] ([^\r\n]+)"

    match = re.fullmatch(pattern, line)

    if match is None:
        return None

    return {
        "level": match.group(1),
        "id": int(match.group(2)),
        "message": match.group(3)
    }

def main():
    line = "ERROR [id-42] Timeout"

    print(parse_log(line))

if __name__ == "__main__":
    main()

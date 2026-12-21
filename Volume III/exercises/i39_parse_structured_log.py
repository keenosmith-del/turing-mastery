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

def parse_log_v2(line: str) -> dict | None:
    if "\n" in line or "\r" in line:
        return None

    parts = line.split(" ", 2)

    if len(parts) != 3:
        return None

    level = parts[0]
    id_field = parts[1]
    message = parts[2]

    if level not in ["INFO", "WARN", "ERROR"]:
        return None

    if not id_field.startswith("[id=]"):
        return None

    if not id_field.endswith("]"):
        return None

    number = id_field[4:-1]

    if not 1 <= len(number) <= 18:
        return None

    if not number.isascii() or not number.isdecimal():
        return None

    if not message:
        return None

    return {
        "level": level,
        "id": int(number),
        "message": message
    }


def main():
    line = "ERROR [id-42] Timeout"

    print(parse_log(line))

if __name__ == "__main__":
    main()

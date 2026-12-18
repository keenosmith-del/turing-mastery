# B30 | Summarise application log records


def error_summary(lines: list[str]) -> dict[str, int]:
    counts = {}

    for line in lines:
        fields = line.split("|")

        if len(fields) != 3:
            continue

        timestamp = fields[0].strip()
        level = fields[1].strip()
        service = fields[2].strip()

        if not timestamp or not level or not service:
            continue

        if level != "ERROR":
            continue

        if service in counts:
            counts[service] += 1
        else:
            counts[service] = 1

    return counts


def main() -> None:
    lines = [
        "10:00|ERROR|api",
        "10:01|INFO|api",
        "10:02|ERROR|worker",
        "10:03|ERROR|api",
        "10:04| ERROR | database ",
        "10:05|ERROR|",
        "bad",
    ]

    print(error_summary(lines))

if __name__ == "__main__":
    main()

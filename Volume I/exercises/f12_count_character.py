# F12 | Count occurrences of a character


def count_character(text: str, target: str, case_sensitive: bool = True) -> int:

    if len(target) != 1:
        raise ValueError("Target must contain exactly one character")

    if case_sensitive:
        return text.count(target)

    target = target.casefold()
    count = 0

    for char in text:
        if char.casefold() == target:
            count += 1

    return count


def main() -> None:
    text = input("Enter text: ")
    target = input("Find character: ")

    while True:
        choice = input("Case sensitive (True / False): ").strip().lower()

        if choice == "true":
            case_sensitive = True
            break
        elif choice == "false":
            case_sensitive = False
            break
        else:
            print("Please enter True or False.")

    try:
        count = count_character(text, target, case_sensitive)

        print(f"Occurrences of {target!r} in {text!r}: {count}")

    except ValueError as e:
        print(f"ValueError: {e}")


if __name__ == "__main__":
    main()

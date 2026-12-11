# F08 | Validate a palindrome


def is_palindrome(text: str) -> bool:
    cleaned_text = ""

    for char in text:
        if char.isalnum():
            cleaned_text += char.lower()

    reversed_text = cleaned_text[::-1]

    return cleaned_text == reversed_text


def main() -> None:
    text = input("Enter text: ")

    if is_palindrome(text):
        print(f"{text} is a palindrome")
    else:
        print(f"{text} is not a palindrome")


if __name__ == "__main__":
    main()

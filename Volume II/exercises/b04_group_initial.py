# B04 | Group words by initial letter
# Run python3 exercises/b04_group_initial.py

def group_initial(words: list[str]) -> dict[str, list[str]]:
    words_dict = {}

    for word in words:
        if not word:
            continue
        
        first_letter = word[0].lower()

        if first_letter in words_dict:
            words_dict[first_letter].append(word)
        else:
            words_dict[first_letter] = [word]

    return words_dict

def main() -> None:
    words = ["Apple", "bee", "ant", "cloud", "tree", "bear"]

    print(f"Grouped initials: {group_initial(words)}")

if __name__ == "__main__":
    main()


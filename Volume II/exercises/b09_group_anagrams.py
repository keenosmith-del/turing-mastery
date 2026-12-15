# B09 | Group anagrams
# Run python3 exercises/b09_group_anagrams.py

from collections import Counter

# Approach 1:
def group_anagrams_v1(words: list[str]) -> list[list[str]]:
    seen = set()
    anagrams = []

    for word in words:
        if word not in seen:
            temp_array = []

            for i in range(len(words)):
                if words[i] not in seen:
                    if Counter(list(word)) == Counter(list(words[i])):
                        temp_array.append(words[i])
                        seen.add(words[i])

            anagrams.append(temp_array)

    return anagrams

# Approach 2: given
def group_anagrams_v2(words: list[str]) -> list[list[str]]:
    groups = {}

    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)

    return list(groups.values())

# Approach 3:
def group_anagrams_v3(words: list[str]) -> list[list[str]]:
    groups = {}

    for word in words:
        counts = [0] * 26

        for char in word:
            index = ord(char) - ord("a")
            counts[index] += 1

        key = tuple(counts)

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())

def main() -> None:
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]

    print(f"Anagrams: {group_anagrams_v1(words)}")

if __name__ == "__main__":
    main()


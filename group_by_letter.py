# Given a list of words, return a dictionary where keys are first letters,
# and values are lists of words starting with that letter.

def group_by_first_letter(words):
    result = {}
    for word in words:
        if not word:
            continue
        first = word[0]
        if first not in result:
            result[first] = []
        result[first].append(word)

    return result
# Test cases:
print(group_by_first_letter(["apple", "apricot", "banana", "blueberry", "cherry"]))
# Expected: {"a": ["apple", "apricot"], "b": ["banana", "blueberry"], "c": ["cherry"]}

print(group_by_first_letter(["cat", "dog", "camel", "deer", "elephant"]))
# Expected: {"c": ["cat", "camel"], "d": ["dog", "deer"], "e": ["elephant"]}

print(group_by_first_letter([]))
# Expected: {}

print(group_by_first_letter(["zebra"]))
# Expected: {"z": ["zebra"]}

print(group_by_first_letter(["hello", "world", "hi", "how", "are", "you"]))
# Expected: {"h": ["hello", "hi", "how"], "w": ["world"], "a": ["are"], "y": ["you"]}
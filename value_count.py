# Given a dictionary, return a new dictionary where keys are the original values,
# and values are how many times that value appeared.

def value_frequencies(d):
    freq = {}
    for value in d.values():
        if value in freq:
            freq[value] += 1
        else:
            freq[value] = 1
    return freq

# Test cases:
print(value_frequencies({"a": 1, "b": 2, "c": 1, "d": 2, "e": 3}))
# Expected: {1: 2, 2: 2, 3: 1}

print(value_frequencies({"x": 10, "y": 10, "z": 10}))
# Expected: {10: 3}

print(value_frequencies({"a": 5, "b": 5, "c": 5, "d": 5}))
# Expected: {5: 4}

print(value_frequencies({}))
# Expected: {}

print(value_frequencies({"a": 1, "b": 2, "c": 3, "d": 4}))
# Expected: {1: 1, 2: 1, 3: 1, 4: 1}
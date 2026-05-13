# Given a dictionary and a list of keys, ensure each key exists in the dictionary.
# If a key is missing, add it with a default value (0).
# Return the updated dictionary.

def ensure_keys(d, keys, default=0):
    for key in keys:
        if key not in d:
            d[key] = default
    return d

# Test cases:
d1 = {"a": 10, "c": 30}
print(ensure_keys(d1, ["a", "b", "c"], 0))
# Expected: {"a": 10, "b": 0, "c": 30}

d2 = {"x": 5}
print(ensure_keys(d2, ["x", "y", "z"], 100))
# Expected: {"x": 5, "y": 100, "z": 100}

print(ensure_keys({}, [1, 2, 3], 0))
# Expected: {1: 0, 2: 0, 3: 0}

d4 = {"name": "Alice", "age": 25}
print(ensure_keys(d4, ["name", "city", "age"], "unknown"))
# Expected: {"name": "Alice", "age": 25, "city": "unknown"}
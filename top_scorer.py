# Return the key that has the highest value. 
# If multiple keys tie, return any one.
# If dictionary is empty, return None.

def key_with_max_value(d):
    max_key = None
    max_value = float('-inf')

    for key, value in d.items():
        if value > max_value:
            max_value = value
            max_key = key
    return max_key

# Test cases:
print(key_with_max_value({"a": 10, "b": 25, "c": 15}))
# Expected: "b"

print(key_with_max_value({"x": 100, "y": 100, "z": 50}))
# Expected: "x" or "y" (either is fine)

print(key_with_max_value({"only": 42}))
# Expected: "only"

print(key_with_max_value({}))
# Expected: None

print(key_with_max_value({"apple": 5, "banana": 3, "cherry": 8, "date": 8}))
# Expected: "cherry" or "date" (either is fine)
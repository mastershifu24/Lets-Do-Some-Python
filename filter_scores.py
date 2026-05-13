# Return a new dictionary containing only key-value pairs 
#where the value is above a given threshold.

def filter_by_value(d, threshold):
    result = {}
    for key, value in d.items():
        if value > threshold:
            result[key] = value
    return result

# Test cases:
print(filter_by_value({"a": 10, "b": 20, "c": 5, "d": 15}, 10))
# Expected: {"b": 20, "d": 15}

print(filter_by_value({"x": 1, "y": 2, "z": 3}, 5))
# Expected: {}

print(filter_by_value({}, 10))
# Expected: {}

print(filter_by_value({"a": 100, "b": 200}, 150))
# Expected: {"b": 200}

print(filter_by_value({"apple": 5, "banana": 3, "cherry": 8, "date": 2}, 4))
# Expected: {"apple": 5, "cherry": 8}
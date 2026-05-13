# Given two dictionaries, return a new dictionary with keys that exist in BOTH.
# Values should come from the first dictionary.

def dict_intersection(d1, d2):
    result = {} #we start with dictionary that will store our keys and values
    for key in d1:
        if key in d2:
            result[key] = d1[key]
    return result

# Test cases:
d1 = {"a": 1, "b": 2, "c": 3}
d2 = {"b": 99, "c": 100, "d": 101}
print(dict_intersection(d1, d2))
# Expected: {"b": 2, "c": 3}

d1 = {"x": 10, "y": 20}
d2 = {"y": 30, "z": 40}
print(dict_intersection(d1, d2))
# Expected: {"y": 20}

d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}
print(dict_intersection(d1, d2))
# Expected: {}

print(dict_intersection({}, {"a": 1}))
# Expected: {}

print(dict_intersection({"a": 1, "b": 2}, {"a": 10, "b": 20, "c": 30}))
# Expected: {"a": 1, "b": 2}
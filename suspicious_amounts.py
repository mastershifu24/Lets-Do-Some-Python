# Given a list of transaction amounts, return a list of amounts that appear more than once.
# These could be suspicious (same amount from different customers).
# If no duplicates, return empty list.

def find_suspicious_amounts(transactions):
    seen = set()
    duplicates = set()
    for amount in transactions:
        if amount in seen:
            duplicates.add(amount)
        else:
            seen.add(amount)
    return list(duplicates)

# Test cases:
transactions1 = [100.00, 250.50, 100.00, 300.75, 250.50, 100.00]
print(find_suspicious_amounts(transactions1))
# Expected: [100.00, 250.50]  (each appears more than once)

transactions2 = [50.00, 75.25, 100.00]
print(find_suspicious_amounts(transactions2))
# Expected: []  (no duplicates)

transactions3 = [1000.00, 1000.00, 1000.00]
print(find_suspicious_amounts(transactions3))
# Expected: [1000.00]

print(find_suspicious_amounts([]))
# Expected: []
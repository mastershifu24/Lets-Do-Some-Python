# Given a list of transactions, return a summary dictionary with:
# - total_amount: sum of all amounts
# - average_amount: average of all amounts (rounded to 2 decimals)
# - highest_amount: maximum amount
# - transaction_count: number of transactions

def summarize_transactions(transactions):
    if not transactions:
        return {
            "total_amount": 0,
            "average_amount": 0,
            "highest_amount": 0,
            "transaction_count": 0
        }

    total_amount = 0
    highest_amount = float('-inf')
    transaction_count = 0

    for amount in transactions:
        total_amount += amount
        transaction_count += 1
        if amount > highest_amount:
            highest_amount = amount

    average_amount = round(total_amount / transaction_count, 2)

    return {
        "total_amount": total_amount,
        "average_amount": average_amount,
        "highest_amount": highest_amount,
        "transaction_count": transaction_count
    }
# Test cases:
transactions1 = [100.00, 250.50, 100.00, 300.75, 250.50, 100.00]
print(summarize_transactions(transactions1))
# Expected: {"total_amount": 1101.75, "average_amount": 183.62, "highest_amount": 300.75, "transaction_count": 6}

transactions2 = [50.00, 75.25, 100.00]
print(summarize_transactions(transactions2))
# Expected: {"total_amount": 225.25, "average_amount": 75.08, "highest_amount": 100.00, "transaction_count": 3}

print(summarize_transactions([]))
# Expected: {"total_amount": 0, "average_amount": 0, "highest_amount": 0, "transaction_count": 0}

transactions3 = [1000.00]
print(summarize_transactions(transactions3))
# Expected: {"total_amount": 1000.00, "average_amount": 1000.00, "highest_amount": 1000.00, "transaction_count": 1}
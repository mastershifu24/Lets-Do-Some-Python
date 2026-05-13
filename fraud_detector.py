# A fraud analyst suspects that multiple transactions from the same customer
# within 60 seconds might indicate a bot.
#
# Given a list of transactions, each with:
#   - customer_id: int
#   - timestamp: int (seconds since epoch)
#   - amount: float
#
# Return a list of customer_id who have 3 or more transactions
# within any 60-second window.

def find_fraud_customers(transactions):
    #edge case: empty list
    if not transactions:
        return []

    #step 1 - group timestamps by customer_id
    customer_transactions = {}
    for transaction in customer_transactions:
        customer_id = transaction["customer_id"]
        timestamp = transaction["timestamp"]

        if customer_id not in transactions:
            customer_transactions[customer_id] = []
        customer_transactions[customer_id].append(timestamp)
# Test cases:
transactions1 = [
    {"customer_id": 101, "timestamp": 100, "amount": 50.00},
    {"customer_id": 101, "timestamp": 120, "amount": 55.00},
    {"customer_id": 101, "timestamp": 130, "amount": 60.00},
    {"customer_id": 102, "timestamp": 200, "amount": 100.00},
    {"customer_id": 102, "timestamp": 300, "amount": 100.00},
]
print(find_fraud_customers(transactions1))
# Expected: [101]

transactions2 = [
    {"customer_id": 201, "timestamp": 1000, "amount": 10.00},
    {"customer_id": 201, "timestamp": 1050, "amount": 10.00},
    {"customer_id": 202, "timestamp": 2000, "amount": 20.00},
]
print(find_fraud_customers(transactions2))
# Expected: []

transactions3 = [
    {"customer_id": 301, "timestamp": 500, "amount": 5.00},
    {"customer_id": 301, "timestamp": 510, "amount": 5.00},
    {"customer_id": 301, "timestamp": 520, "amount": 5.00},
    {"customer_id": 301, "timestamp": 600, "amount": 5.00},
]
print(find_fraud_customers(transactions3))
# Expected: [301]

print(find_fraud_customers([]))
# Expected: []
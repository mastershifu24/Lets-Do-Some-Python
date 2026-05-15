# Problem: Flag Users with Rapid Success
# A product team notices that some users complete actions suspiciously fast. 
# They want to flag users who have 5 or more actions within any 10-second window.
# You're given a list of events, each with:
# user_id: int
# timestamp: int (seconds since epoch)
# action: string
# Return a list of user_id who meet the threshold.

def find_rapid_users(events):
    if not events:
        return []

    customer_times = {}
    for event in events:
        user_id = event["user_id"]
        timestamp = event["timestamp"]

        if user_id not in customer_times:
            customer_times[user_id] = []
        customer_times[user_id].append(timestamp)

    fraudulent_users = []
    for user_id, timestamps in customer_times.items():
        timestamps.sort()
        left = 0

        for right in range(len(timestamps)):
            while timestamps[right] - timestamps[left] > 10:
                left += 1

            if right - left + 1 >= 5:
                fraudulent_users.append(user_id)
                break
    return fraudulent_users

events1 = [
    {"user_id": 101, "timestamp": 1000, "action": "click"},
    {"user_id": 101, "timestamp": 1002, "action": "click"},
    {"user_id": 101, "timestamp": 1004, "action": "click"},
    {"user_id": 101, "timestamp": 1006, "action": "click"},
    {"user_id": 101, "timestamp": 1008, "action": "click"},
    {"user_id": 102, "timestamp": 2000, "action": "click"},
]
print(find_rapid_users(events1))
# Expected: [101]

events2 = [
    {"user_id": 201, "timestamp": 1000, "action": "click"},
    {"user_id": 201, "timestamp": 1005, "action": "click"},
    {"user_id": 201, "timestamp": 1015, "action": "click"},
    {"user_id": 202, "timestamp": 2000, "action": "click"},
]
print(find_rapid_users(events2))
# Expected: []

events3 = [
    {"user_id": 301, "timestamp": 500, "action": "click"},
    {"user_id": 301, "timestamp": 502, "action": "click"},
    {"user_id": 301, "timestamp": 504, "action": "click"},
    {"user_id": 301, "timestamp": 506, "action": "click"},
    {"user_id": 301, "timestamp": 510, "action": "click"},
    {"user_id": 301, "timestamp": 520, "action": "click"},
]
print(find_rapid_users(events3))
# Expected: [301]

events4 = []
print(find_rapid_users(events4))
# Expected: []

events5 = [
    {"user_id": 601, "timestamp": 1000, "action": "click"},
    {"user_id": 601, "timestamp": 1002, "action": "click"},
    {"user_id": 601, "timestamp": 1004, "action": "click"},
    {"user_id": 601, "timestamp": 1006, "action": "click"},
    {"user_id": 601, "timestamp": 1011, "action": "click"},  # 1000 to 1011 = 11 seconds
]
print(find_rapid_users(events5))
# Expected: []  (exceeds 10 seconds, so not flagged)
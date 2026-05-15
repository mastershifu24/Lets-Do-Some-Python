# You receive raw JSON event logs from an API. Clean and transform them.
from datetime import datetime, timezone

raw_events = [
    {"user_id": "u1", "event": "login", "timestamp": "2024-01-15T08:30:00Z", "metadata": {"ip": "10.0.0.1"}},
    {"user_id": None, "event": "login", "timestamp": "2024-01-15T09:00:00Z", "metadata": {}},
    {"user_id": "u2", "event": "logout", "timestamp": "invalid-date", "metadata": {"ip": "10.0.0.2"}},
    {"user_id": "u1", "event": "purchase", "timestamp": "2024-01-15T10:00:00Z", "metadata": {"ip": "10.0.0.1"}},
]

def transform_events(raw_events):
    clean = []
    for event in raw_events:
        user_id = event["user_id"]
        if not user_id:
            continue

        ts_raw = event["timestamp"]
        try:
            ts = datetime.fromisoformat(ts_raw.replace("Z", "+00:00"))
        except ValueError:
            continue
        event["timestamp"] = ts
        clean.append(event)

    return clean

result = transform_events(raw_events)

print(len(result))        # should be 3 for now (null skipped, timestamp not yet filtered)
print(result[0])          # u1 login
print(result[1])          # u2 logout  
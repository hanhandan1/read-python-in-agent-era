import json
raw = '{"days": true}'
data = json.loads(raw)
days = data.get("days") if isinstance(data, dict) else None
valid = type(days) is int and 1 <= days <= 7
print("ready to schedule" if valid else "review")

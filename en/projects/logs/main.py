import json
from collections import Counter
raw = ['{"id":"A","ok":false}', '{"id":"A","ok":false}', 'broken', '{"id":"B","ok":false}', '{}']
failures = Counter()
invalid = 0
for line in raw:
    try:
        data = json.loads(line)
    except json.JSONDecodeError:
        invalid += 1
        continue
    if not isinstance(data, dict) or not isinstance(data.get("id"), str) or not data["id"].strip() or type(data.get("ok")) is not bool:
        invalid += 1
        continue
    if not data["ok"]:
        failures[data["id"]] += 1
print("failed events", failures.total(), "distinct tasks", len(failures), "invalid records", invalid)

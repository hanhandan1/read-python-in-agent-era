import json
record = {"title": "index", "done": False, "page": None}
wire = json.dumps(record, ensure_ascii=False)
print(wire)
value = json.loads(wire)
print(type(value).__name__, value)

schema = {"type": "object", "required": ["title", "page"]}
schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}
args = {"title": "algorithm notes"}
missing = [key for key in schema["required"] if key not in args]
print("missing fields", missing)

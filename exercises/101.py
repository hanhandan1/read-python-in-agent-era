schema = {"type": "object", "required": ["title", "page"]}
schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}
args = {"title": "算法笔记"}
missing = [key for key in schema["required"] if key not in args]
print("缺少字段", missing)

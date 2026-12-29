import json
catalog = {7: "山", 9: "海"}
def handle(method, path):
    parts = path.split("/")
    if len(parts) != 3 or parts[:2] != ["", "books"]:
        return 404, {"error": "路径未知"}
    if method != "GET":
        return 405, {"error": "方法不支持"}
    raw = parts[2]
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):
        return 400, {"error": "编号格式"}
    key = int(raw)
    if key not in catalog:
        return 404, {"error": "没有这本书"}
    return 200, {"title": catalog[key]}
for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:
    status, body = handle(method, path)
    print(status, json.dumps(body, ensure_ascii=False))

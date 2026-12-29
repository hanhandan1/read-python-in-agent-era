import json
catalog = {7: "Hill", 9: "Sea"}
def handle(method, path):
    parts = path.split("/")
    if len(parts) != 3 or parts[:2] != ["", "books"]:
        return 404, {"error": "unknown path"}
    if method != "GET":
        return 405, {"error": "unsupported method"}
    raw = parts[2]
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):
        return 400, {"error": "invalid ID"}
    key = int(raw)
    if key not in catalog:
        return 404, {"error": "book not found"}
    return 200, {"title": catalog[key]}
for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:
    status, body = handle(method, path)
    print(status, json.dumps(body, ensure_ascii=False))

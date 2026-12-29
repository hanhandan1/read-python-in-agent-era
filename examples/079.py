from urllib.request import Request
import json
payload = json.dumps({"title": "书"}, ensure_ascii=False)
body = payload.encode("utf-8")
req = Request("https://example.invalid/notes", data=body, method="POST")
req.add_header("Content-Type", "application/json")
print(req.get_method(), req.selector)
print(len(payload), len(req.data))

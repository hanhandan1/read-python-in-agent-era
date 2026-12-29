import requests
draft = requests.Request("GET", "https://example.invalid/notes", params={"q": "A&B"})
with requests.Session() as session:
    session.trust_env = False
    session.headers["X-Reader"] = "book"
    ready = session.prepare_request(draft)
    print(ready.method, ready.path_url)
    print(ready.headers.get("X-Reader", "missing"))

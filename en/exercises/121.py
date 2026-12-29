rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]
scopes = {"public", "internal"}
catalog = {}
seen = set()
for key, scope, text in rows:
    if key in seen or not text.strip():
        raise ValueError("review the data")
    seen.add(key)
    if scope in scopes:
        catalog[key] = text
print(list(catalog))

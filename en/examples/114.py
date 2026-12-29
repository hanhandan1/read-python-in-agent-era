base = {"mode": "brief", "limit": 3}
profile = {"mode": "detailed"}
flags = {"mode": "brief"}
active = {}
for source, data in [("defaults", base), ("profile", profile), ("CLI", flags)]:
    active = active | data
    print(source, active["mode"])
print(active["limit"])

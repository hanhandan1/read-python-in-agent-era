base = {"mode": "简报", "limit": 3}
profile = {"mode": "详细"}
flags = {"mode": "简报"}
active = {}
for source, data in [("默认", base), ("个人", profile), ("本次", flags)]:
    active = active | data
    print(source, active["mode"])
print(active["limit"])

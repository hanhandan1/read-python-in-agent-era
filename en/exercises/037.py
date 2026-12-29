rows = [("find", 1), ("summarize", 3), ("find", 0)]
versions = {name: version for name, version in rows}
names = {name for name, version in rows}
print(len(rows), len(names), versions["find"])

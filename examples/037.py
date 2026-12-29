rows = [("查找", 1), ("摘要", 3), ("查找", 2)]
versions = {name: version for name, version in rows}
names = {name for name, version in rows}
print(len(rows), len(names), versions["查找"])

pages = {"a": (["A"], "b"), "b": ([], None), "c": (["B"], None)}
cursor = "a"
results = []
seen = set()
while cursor is not None:
    if cursor in seen:
        raise ValueError("repeated cursor")
    seen.add(cursor)
    items, cursor = pages[cursor]
    results.extend(items)
print(results)

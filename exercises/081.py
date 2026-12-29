pages = {"a": (["甲"], "b"), "b": ([], None), "c": (["乙"], None)}
cursor = "a"
results = []
seen = set()
while cursor is not None:
    if cursor in seen:
        raise ValueError("游标重复")
    seen.add(cursor)
    items, cursor = pages[cursor]
    results.extend(items)
print(results)

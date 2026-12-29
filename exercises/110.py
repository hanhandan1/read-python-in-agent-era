def researcher():
    return {"id": 4, "quote": "周末开放"}
def reviewer(candidate, records):
    source = records.get(candidate["id"])
    return source is not None and source == candidate["quote"]
archive = {4: "周末闭馆"}
draft = researcher()
approved = reviewer(draft, archive)
print("引用一致" if approved else "退回")

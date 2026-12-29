def researcher():
    return {"id": 4, "quote": "open weekends"}
def reviewer(candidate, records):
    source = records.get(candidate["id"])
    return source is not None and source == candidate["quote"]
archive = {4: "closed weekends"}
draft = researcher()
approved = reviewer(draft, archive)
print("citation matches" if approved else "send back")

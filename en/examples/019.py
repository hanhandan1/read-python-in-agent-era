record = {"title": "API guide", "score": None}
title = record["title"]
score = record.get("score", 0)
print(title, "score" in record, score)

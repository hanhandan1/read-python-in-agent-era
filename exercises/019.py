record = {"title": "接口说明"}
title = record["title"]
score = record.get("score", 0)
print(title, "score" in record, score)

catalog = {"R1": "周末可自助还书", "R3": "补卡请到前台"}
question = "能预约座位吗"
normalized = question.replace("周日", "周末")
terms = [word for word in ("周末", "还书", "补卡") if word in normalized]
matches = []
for key, text in catalog.items():
    if terms and all(word in text for word in terms):
        matches.append(key)
print(terms, matches)

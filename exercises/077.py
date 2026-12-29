from collections import Counter
events = ["搜索", "摘要", "搜索", "摘要", "排序"]
counts = Counter(events)
print(counts.most_common(2))
print(counts.get("翻译"))

from collections import Counter
events = ["search", "summarize", "search", "summarize", "sort"]
counts = Counter(events)
print(counts.most_common(2))
print(counts.get("translate"))

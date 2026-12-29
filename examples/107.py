query = {"周末", "还书"}
docs = {"甲": {"工作日", "还书"}, "乙": {"周末", "还书"}, "丙": {"借书"}}
scores = [(key, len(words & query)) for key, words in docs.items()]
ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)
k = 1
print(ranked[:k])

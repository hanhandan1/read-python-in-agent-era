query = {"weekend", "return"}
docs = {"A": {"weekday", "return"}, "B": {"weekend", "return"}, "C": {"borrow"}}
scores = [(key, len(words & query)) for key, words in docs.items()]
ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)
k = 2
print(ranked[:k])

cases = [("B", ["A", "B"]), ("C", ["C", "D"]), ("E", ["A", "D"])]
k = 2
hits = [target in ranking[:k] for target, ranking in cases]
passed = sum(hits)
print(hits, f"{passed}/{len(cases)}")

cases = [("乙", ["甲", "乙"]), ("丙", ["丙", "丁"]), ("戊", ["甲", "丁"])]
k = 2
hits = [target in ranking[:k] for target, ranking in cases]
passed = sum(hits)
print(hits, f"{passed}/{len(cases)}")

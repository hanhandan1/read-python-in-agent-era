from math import exp
scores = [3.0, 1.0]
temperature = 1.0
peak = max(scores)
weights = [exp((s - peak) / temperature) for s in scores]
total = sum(weights)
print([round(w / total, 3) for w in weights])

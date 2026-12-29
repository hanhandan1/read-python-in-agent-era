docs = {"tests": (0.8, 0.6), "style": (0.6, 0.8)}
q = (1, 0)
scores = {k: sum(a*b for a, b in zip(q, v, strict=True)) for k, v in docs.items()}
best = max(scores, key=scores.get)
limit = 0.75
print(best, best if scores[best] >= limit else None)

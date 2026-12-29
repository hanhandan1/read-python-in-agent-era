hidden = [2, 1]
weights = {"read": [2, 0], "stop": [0, 1]}
scores = {}
for token, row in weights.items():
    scores[token] = sum(a*b for a, b in zip(hidden, row, strict=True))
print(scores, max(scores, key=scores.get))

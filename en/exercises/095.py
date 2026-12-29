weights = [0.25, 0.75]
values = [4, 12]
parts = [w * v for w, v in zip(weights, values, strict=True)]
print(parts, sum(parts))

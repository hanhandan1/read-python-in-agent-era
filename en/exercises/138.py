table = [[3, 0, 1], [0, 3, 1]]
ids = [0, 1, 0]
rows = [table[i] for i in ids]
columns = zip(*rows, strict=True)
print([sum(c) / len(rows) for c in columns])

from math import hypot
query = (1, 0)
note = (3, 4)
dot = sum(x * y for x, y in zip(query, note, strict=True))
similarity = dot / (hypot(*query) * hypot(*note))
print(round(similarity, 3))

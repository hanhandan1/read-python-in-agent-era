memory = {("ana", "book"): ("pytest", 10, "user")}
now = 10
row = memory.get(("ana", "book"))
valid = row is not None and now < row[1]
print(row[0] if valid else None)

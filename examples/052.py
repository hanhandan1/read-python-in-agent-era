scores = [2, 5, 9]
limit = 4
chosen = (n for n in scores if n >= limit)
limit = 8
print(list(chosen))

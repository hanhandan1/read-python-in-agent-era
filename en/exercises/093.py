budget = 20 - 6 - 6
history = [("follow-up", 3), ("example", 6), ("original request", 5)]
keep = []
for label, cost in history:
    if cost > budget:
        break
    keep.append(label)
    budget -= cost
print(keep, budget)

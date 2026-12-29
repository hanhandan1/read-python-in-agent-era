budget = 20 - 6 - 6
history = [("追问", 3), ("示例", 6), ("最初需求", 5)]
keep = []
for label, cost in history:
    if cost > budget:
        break
    keep.append(label)
    budget -= cost
print(keep, budget)

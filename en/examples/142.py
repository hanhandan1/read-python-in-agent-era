reserve = 2
room = 14 - reserve - 4
prompt = ["scope"]
for label, cost in [("error", 5), ("example", 3)]:
    if cost <= room:
        prompt.append(label)
        room -= cost
print(prompt, room)

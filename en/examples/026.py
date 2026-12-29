rows = ["A", "", "B", "C"]
shown = []
for title in rows:
    if not title:
        continue
    shown.append(title)
    if len(shown) == 2:
        break
print(shown)

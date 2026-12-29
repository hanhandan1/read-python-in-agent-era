steps = ["scan", "test", "report"]
receipts = {"scan"}
checkpoint = 1
ran = []
for key in steps[checkpoint:]:
    if key not in receipts:
        ran.append(key)
        receipts.add(key)
print(ran)

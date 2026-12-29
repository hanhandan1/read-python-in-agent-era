current = 2
events = [(2, "new"), (1, "old")]
view = "loading"
for number, text in events:
    if number == current:
        view = text
print(view)

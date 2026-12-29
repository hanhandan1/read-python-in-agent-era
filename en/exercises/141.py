tools = {"lookup": lambda: "main.py"}
seen = []
for turn in range(1):
    action = "answer" if seen else "lookup"
    if action == "answer":
        print(seen[-1])
        break
    seen.append(tools[action]())
else:
    print("incomplete")

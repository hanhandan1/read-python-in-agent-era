tools = ["query", "summarize"]
cursor = iter(tools)
print(next(cursor))
print(list(cursor))
print(next(cursor, "end"))

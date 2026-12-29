tools = ["query", "summarize"]
cursor = iter(tools)
print(next(cursor))
print(list(tools))
print(next(cursor, "end"))

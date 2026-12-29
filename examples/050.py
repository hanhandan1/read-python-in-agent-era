tools = ["查询", "摘要"]
cursor = iter(tools)
print(next(cursor))
print(list(cursor))
print(next(cursor, "结束"))

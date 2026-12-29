planned = {"指南", "索引", "示例"}
seen = set(["索引", "索引", "附录"])
missing = seen - planned
print(sorted(missing), sorted(planned & seen))

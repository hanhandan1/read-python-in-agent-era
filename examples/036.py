users = [{"name": "安", "age": 18}, {"name": "宁"}, {"name": "晓", "age": 20}]
names = [user.get("name") for user in users if user.get("age", 0) >= 18]
expanded = []
for user in users:
    if user.get("age", 0) >= 18:
        expanded.append(user.get("name"))
print(names, expanded, names == expanded)

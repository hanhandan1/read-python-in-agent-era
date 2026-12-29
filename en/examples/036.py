users = [{"name": "Ann", "age": 18}, {"name": "Ning"}, {"name": "Sam", "age": 20}]
names = [user.get("name") for user in users if user.get("age", 0) >= 18]
expanded = []
for user in users:
    if user.get("age", 0) >= 18:
        expanded.append(user.get("name"))
print(names, expanded, names == expanded)

stats = {"done": 0}
first = stats["done"]
second = stats["done"]
stats["done"] = first + 1
stats["done"] = second + 1
print(stats["done"])

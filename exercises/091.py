stats = {"done": 0}
first = stats["done"]
second = stats["done"]
stats["done"] = first + 1
stats["done"] = stats["done"] + 1
print(stats["done"])

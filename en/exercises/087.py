import pickle
parent = {"tags": ["A"]}
payload = pickle.dumps(parent)
worker = parent.copy()
worker["tags"].append("B")
print(parent["tags"], worker["tags"])

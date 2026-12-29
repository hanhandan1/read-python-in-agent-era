import pickle
parent = {"tags": ["A"]}
payload = pickle.dumps(parent)
worker = pickle.loads(payload)
worker["tags"].append("B")
print(parent["tags"], worker["tags"])

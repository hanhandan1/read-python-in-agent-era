import pickle
parent = {"tags": ["甲"]}
payload = pickle.dumps(parent)
worker = pickle.loads(payload)
worker["tags"].append("乙")
print(parent["tags"], worker["tags"])

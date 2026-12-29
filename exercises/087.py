import pickle
parent = {"tags": ["甲"]}
payload = pickle.dumps(parent)
worker = parent.copy()
worker["tags"].append("乙")
print(parent["tags"], worker["tags"])

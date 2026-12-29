import copy
active = {"tools": ["find"]}
shallow = active.copy()
deep = copy.deepcopy(active)
active["tools"].append("summarize")
print(shallow["tools"], deep["tools"])

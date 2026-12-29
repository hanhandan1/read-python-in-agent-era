import copy
active = {"tools": ["查找"]}
shallow = active.copy()
deep = copy.deepcopy(active)
active["tools"].append("摘要")
print(shallow["tools"], deep["tools"])

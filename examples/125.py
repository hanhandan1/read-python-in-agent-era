def answer(keys, catalog):
    if not keys:
        return "暂无资料"
    if len(keys) != 1:
        return "请核对版本"
    key = keys[0]
    text = catalog.get(key)
    if not text:
        return "来源已失效"
    return f"据【{key}】原文，{text}。"
public = {"R1": "周末可自助还书", "R3": "补卡请到前台"}
print(answer(["R3"], public))

rows = [("R1", "公开", "周末可自助还书"), ("R2", "内部", "值班表"), ("R3", "公开", "周末补卡请到前台")]
public = {k: t for k, scope, t in rows if scope == "公开"}
def search(question):
    text = question.replace("周日", "周末")
    words = [w for w in ("周末", "还书", "补卡", "值班表") if w in text]
    return [k for k, t in public.items() if words and all(w in t for w in words)]
def answer(question):
    hits = search(question)
    if not hits:
        return "暂无资料"
    if len(hits) > 1:
        return "请核对版本"
    key = hits[0]
    return f"【{key}】{public[key]}"
cases = [("周日还书", "【R1】周末可自助还书"), ("值班表", "暂无资料"), ("补卡", "【R3】补卡请到前台"), ("周末补卡", "暂无资料")]
for question, expected in cases:
    actual = answer(question)
    print(question, actual, "通过" if actual == expected else "未通过")

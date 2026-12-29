from tools import search


TOPICS = {
    "周末还书": ("周末", "还书"),
    "还书": ("还书",),
    "补卡": ("补卡",),
    "值班表": ("值班表",),
    "周末补卡": ("周末", "补卡"),
}


def normalize(question):
    return question.strip().replace("周日", "周末")


def propose(question):
    text = normalize(question)
    if text not in TOPICS:
        return None
    return {"name": "search", "topic": text}


def answer(question, budget=1, decide=propose):
    if type(budget) is not int or budget < 1:
        return "没有查询额度"
    request = decide(question)
    if request is None:
        return "请按支持的主题提问"
    if type(request) is not dict or set(request) != {"name", "topic"}:
        return "拒绝请求"
    topic = request["topic"]
    if request["name"] != "search" or type(topic) is not str or topic not in TOPICS:
        return "拒绝请求"
    if topic != normalize(question):
        return "请求偏离原问题"
    hits = search(TOPICS[topic])
    if not hits:
        return "暂无资料"
    if len(hits) > 1:
        return "请核对版本"
    key, text = hits[0]
    return f"【{key}】{text}"

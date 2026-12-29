from tools import search


TOPICS = {
    "weekend return": ("weekend", "return"),
    "return": ("return",),
    "replacement": ("replacement",),
    "roster": ("roster",),
    "weekend replacement": ("weekend", "replacement"),
}


def normalize(question):
    return question.strip().replace("Sunday", "weekend")


def propose(question):
    text = normalize(question)
    if text not in TOPICS:
        return None
    return {"name": "search", "topic": text}


def answer(question, budget=1, decide=propose):
    if type(budget) is not int or budget < 1:
        return "no search budget"
    request = decide(question)
    if request is None:
        return "please use a supported topic"
    if type(request) is not dict or set(request) != {"name", "topic"}:
        return "request denied"
    topic = request["topic"]
    if request["name"] != "search" or type(topic) is not str or topic not in TOPICS:
        return "request denied"
    if topic != normalize(question):
        return "topic mismatch"
    hits = search(TOPICS[topic])
    if not hits:
        return "no evidence"
    if len(hits) > 1:
        return "check versions"
    key, text = hits[0]
    return f"[{key}]{text}"

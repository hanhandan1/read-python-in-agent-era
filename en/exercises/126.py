rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "weekend replacement at front desk")]
public = {k: t for k, scope, t in rows if scope == "public"}
def search(question):
    text = question.replace("Sunday", "weekend")
    words = [w for w in ("weekend", "return", "replacement", "roster") if w in text]
    return [k for k, t in public.items() if words and all(w in t for w in words)]
def answer(question):
    hits = search(question)
    if not hits:
        return "no evidence"
    if len(hits) > 1:
        return "check versions"
    key = hits[0]
    return f"[{key}]{public[key]}"
cases = [("Sunday return", "[R1]weekend self-service returns"), ("roster", "no evidence"), ("replacement", "[R3]replacement at front desk"), ("weekend replacement", "no evidence")]
for question, expected in cases:
    actual = answer(question)
    print(question, actual, "PASS" if actual == expected else "FAIL")

import json
def classify(status, body):
    if status == 204:
        return "无正文"
    if not 200 <= status < 300:
        return "检查请求"
    data = json.loads(body)
    if isinstance(data, dict) and isinstance(data.get("answer"), str):
        return data["answer"]
    return "字段不符"
print(classify(200, '{"answer": "7"}'))
print(classify(204, ""))

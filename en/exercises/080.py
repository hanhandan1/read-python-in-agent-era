import json
def classify(status, body):
    if status == 204:
        return "no body"
    if not 200 <= status < 300:
        return "check request"
    data = json.loads(body)
    if isinstance(data, dict) and isinstance(data.get("answer"), str):
        return data["answer"]
    return "wrong field type"
print(classify(200, '{"answer": "7"}'))
print(classify(204, ""))

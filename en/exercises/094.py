import json
article = "Submit by Friday"
task = "turn this into a reminder"
request = {"task": task, "material": article, "format": "one sentence"}
print(json.dumps(request, ensure_ascii=False))

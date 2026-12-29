import json
article = "Submit by Friday"
task = "extract the deadline"
request = {"task": task, "material": article, "format": "one sentence"}
print(json.dumps(request, ensure_ascii=False))

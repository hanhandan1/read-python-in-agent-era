import json
article = "请在周五前交稿"
task = "提取截止时间"
request = {"任务": task, "材料": article, "格式": "一句话"}
print(json.dumps(request, ensure_ascii=False))

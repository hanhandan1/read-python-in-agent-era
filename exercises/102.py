def count(text):
    return len(text)
tools = {"count": count}
call = {"name": "publish", "text": "查目录"}
tool = tools.get(call["name"])
if tool is not None and isinstance(call["text"], str):
    print(tool(call["text"]))
else:
    print("拒绝请求")

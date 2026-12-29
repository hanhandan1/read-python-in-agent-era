catalog = {"R1": "周末可自助还书", "R3": "补卡请到前台"}
def search(term):
    return [key for key, text in catalog.items() if term in text]
tools = {"search": search}
request = {"name": "search", "term": "补卡"}
tool = tools.get(request.get("name"))
term = request.get("term")
if tool is None or term not in ("还书", "补卡"):
    print("暂不支持")
else:
    print(tool(term))

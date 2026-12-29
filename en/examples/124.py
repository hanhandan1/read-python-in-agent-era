catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
def search(term):
    return [key for key, text in catalog.items() if term in text]
tools = {"search": search}
request = {"name": "search", "term": "replacement"}
tool = tools.get(request.get("name"))
term = request.get("term")
if tool is None or term not in ("return", "replacement"):
    print("unsupported")
else:
    print(tool(term))

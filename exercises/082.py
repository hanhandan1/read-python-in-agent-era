def list_notes():
    return 200, ["序"]
routes = {("GET", "/notes"): list_notes}
def dispatch(method, path):
    handler = routes.get((method, path))
    if handler is not None:
        return handler()
    if any(p == path for _, p in routes):
        return 405, "方法不允许"
    return 404, "路径不存在"
print(dispatch("GET", "/notes"))
print(dispatch("POST", "/missing"))

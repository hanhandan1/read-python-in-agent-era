def list_notes():
    return 200, ["preface"]
routes = {("GET", "/notes"): list_notes}
def dispatch(method, path):
    handler = routes.get((method, path))
    if handler is not None:
        return handler()
    if any(p == path for _, p in routes):
        return 405, "method not allowed"
    return 404, "path not found"
print(dispatch("GET", "/notes"))
print(dispatch("POST", "/missing"))

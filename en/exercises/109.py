routes = {("draft", "submit"): "in review", ("in review", "PASS"): "approved", ("approved", "publish"): "published"}
state = "draft"
events = ["submit", "PASS", "publish"]
for event in events:
    target = routes.get((state, event))
    if target is None:
        print("denied", event)
        break
    state = target
print("current", state)

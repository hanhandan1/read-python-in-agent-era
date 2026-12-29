routes = {("草稿", "送审"): "待审", ("待审", "通过"): "已审", ("已审", "发布"): "已发布"}
state = "草稿"
events = ["送审", "通过", "发布"]
for event in events:
    target = routes.get((state, event))
    if target is None:
        print("拒绝", event)
        break
    state = target
print("当前", state)

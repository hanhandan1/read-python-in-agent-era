def decide(state):
    if "note" not in state:
        return "read"
    if "brief" not in state:
        return "summarize"
    return "stop"
def run(budget):
    state = {}
    actions = []
    for step in range(budget):
        action = decide(state)
        if action == "stop":
            break
        if action == "read":
            state["note"] = "周日还书。节假日另行通知。"
        elif action == "summarize" and "note" in state:
            state["brief"] = state["note"].split("。")[0]
        else:
            raise ValueError("不允许的步骤")
        actions.append(action)
    return actions, state.get("brief", "未完成")
for quota in [0, 1, 2, 4]:
    print(quota, run(quota))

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
            state["note"] = "Sunday return. Separate notice for holidays."
        elif action == "summarize" and "note" in state:
            state["brief"] = state["note"].split(".")[0]
        else:
            raise ValueError("unsupported step")
        actions.append(action)
    return actions, state.get("brief", "incomplete")
for quota in [0, 1, 2, 4]:
    print(quota, run(quota))

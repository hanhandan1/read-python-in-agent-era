def reduce_steps(prior, delta):
    return prior + delta
state = {"steps": ["read"]}
update = {"steps": ["test"]}
state["steps"] = reduce_steps(state["steps"], update["steps"])
print(state["steps"])

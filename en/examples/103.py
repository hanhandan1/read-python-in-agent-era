requests = [("a", "author"), ("b", "year")]
returns = [("b", "2025"), ("a", "editors")]
by_id = dict(returns)
for call_id, field in requests:
    value = by_id.get(call_id, "pending")
    print(field, value)

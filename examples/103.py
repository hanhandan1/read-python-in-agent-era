requests = [("a", "作者"), ("b", "年份")]
returns = [("b", "2025"), ("a", "编辑组")]
by_id = dict(returns)
for call_id, field in requests:
    value = by_id.get(call_id, "尚未返回")
    print(field, value)

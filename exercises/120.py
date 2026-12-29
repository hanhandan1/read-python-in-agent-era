cases = [("周日还书", "公开", "R1"), ("值班表", "公开", None), ("补卡", "公开", "R3")]
def draft(question):
    return {"周日还书": "R1", "值班表": "R2"}.get(question)
for question, scope, expected in cases:
    result = draft(question)
    if result != expected:
        print("需要修复", scope, question)
print("已检查", len(cases))

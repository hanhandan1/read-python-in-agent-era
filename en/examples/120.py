cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", None)]
def draft(question):
    return {"Sunday return": "R1", "roster": "R2"}.get(question)
for question, scope, expected in cases:
    result = draft(question)
    if result != expected:
        print("fix needed", scope, question)
print("checked", len(cases))

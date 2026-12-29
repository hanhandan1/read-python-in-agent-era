trace = ("问题", "答案")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)

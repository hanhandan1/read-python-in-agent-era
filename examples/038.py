trace = ("问题", "查词", "查页码", "答案")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)

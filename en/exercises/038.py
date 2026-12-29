trace = ("question", "answer")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)

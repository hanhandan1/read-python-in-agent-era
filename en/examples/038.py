trace = ("question", "look up word", "look up page", "answer")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)

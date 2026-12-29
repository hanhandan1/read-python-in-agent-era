catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
question = "Can I return on Sunday?"
normalized = question.replace("Sunday", "weekend")
terms = [word for word in ("weekend", "return", "replacement") if word in normalized]
matches = []
for key, text in catalog.items():
    if terms and all(word in text for word in terms):
        matches.append(key)
print(terms, matches)

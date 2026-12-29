approved = {("preview", "draft A")}
proposal = ("preview", "draft B")
effects = []
if proposal in approved:
    effects.append(proposal)
else:
    print("confirm again")
print("executed", effects)

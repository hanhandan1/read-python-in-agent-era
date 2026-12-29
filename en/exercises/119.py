approved = {("preview", "draft A")}
proposal = ("preview", "draft A")
effects = []
if proposal in approved:
    effects.append(proposal)
else:
    print("confirm again")
print("executed", effects)

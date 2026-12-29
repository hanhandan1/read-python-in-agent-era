outcomes = [False, False, True]
budget = 2
attempts = 0
ok = False
while attempts < budget and attempts < len(outcomes) and not ok:
    ok = outcomes[attempts]
    attempts += 1
print(attempts, ok)

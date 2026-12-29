balance = 5
cost = 3
outcomes = ["timeout", "success"]
for result in outcomes:
    if balance < cost:
        print("insufficient budget")
        break
    balance -= cost
    print(result, balance)
    if result != "timeout":
        break

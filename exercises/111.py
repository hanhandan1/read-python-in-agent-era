balance = 6
cost = 3
outcomes = ["超时", "成功"]
for result in outcomes:
    if balance < cost:
        print("预算不足")
        break
    balance -= cost
    print(result, balance)
    if result != "超时":
        break

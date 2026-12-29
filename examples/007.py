source = "price * count"
unit = compile(source, "bill.py", "eval")
print(unit.co_names)

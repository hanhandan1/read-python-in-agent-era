source = "price * 2"
unit = compile(source, "bill.py", "eval")
print(unit.co_names)

raw = "-5"
try:
    seconds = int(raw)
except ValueError:
    print("Enter whole seconds")
else:
    print("read", seconds)

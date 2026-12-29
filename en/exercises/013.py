requested = 2
retries = requested or 3
label = requested and "set"
print(retries, label, not requested)

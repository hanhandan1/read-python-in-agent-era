requested = 2
retries = requested or 3
label = requested and "已设置"
print(retries, label, not requested)

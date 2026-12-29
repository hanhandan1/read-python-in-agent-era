raw = "  查找,,摘要,翻译  "
clean = raw.strip()
tools = clean.split(",")
menu = " / ".join(tools)
print(tools, menu)

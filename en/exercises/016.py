raw = "  find,,summarize,translate  "
clean = raw.strip()
tools = clean.split(",")
menu = " / ".join(tools)
print(tools, menu)

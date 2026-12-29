buttons = [("report", "Download", "a.csv"), ("draft", "Download", "b.csv")]
region = "report"
hits = [f for r, name, f in buttons if name == "Download" and (region is None or r == region)]
print(hits[0] if len(hits) == 1 else "stop")

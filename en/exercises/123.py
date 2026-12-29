catalog = {"R1": "weekend self-service returns", "R4": "weekend borrowing paused"}
terms = ("weekend", "return")
hits = [key for key, text in catalog.items() if all(t in text for t in terms)]
if not hits:
    print("no evidence")
elif len(hits) == 1:
    print("cite", hits[0])
else:
    print("check versions", hits)

sources = {"规章-4": "周末可自助还书，人工服务暂停。"}
answer = {"source": "规章-4", "quote": "周末可自助还书"}
excerpt = sources.get(answer["source"])
quote = answer["quote"].strip()
ok = excerpt is not None and bool(quote) and quote in excerpt
print("原文可定位" if ok else "需要复核")

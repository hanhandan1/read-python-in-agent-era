sources = {"policy-4": "weekend self-service returns, staff service unavailable. "}
answer = {"source": "policy-4", "quote": "weekend self-service returns"}
excerpt = sources.get(answer["source"])
quote = answer["quote"].strip()
ok = excerpt is not None and bool(quote) and quote in excerpt
print("quote found" if ok else "review needed")

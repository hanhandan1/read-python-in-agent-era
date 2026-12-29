def answer(keys, catalog):
    if not keys:
        return "no evidence"
    if len(keys) != 1:
        return "check versions"
    key = keys[0]
    text = catalog.get(key)
    if not text:
        return "source expired"
    return f"From [{key}]: {text}."
public = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
print(answer(["R9"], public))

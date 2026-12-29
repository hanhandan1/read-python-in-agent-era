env = {"VERBOSE": " False "}
raw = env.get("VERBOSE", "false")
key = raw.strip().lower()
enabled = {"true": True, "false": False}[key]
print(bool(raw), enabled)

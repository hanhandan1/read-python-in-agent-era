manifest = {"name": "review", "needs": {"read", "write"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")

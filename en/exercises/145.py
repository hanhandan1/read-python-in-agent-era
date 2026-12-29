manifest = {"name": "review", "needs": {"read"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")

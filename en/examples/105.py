plan = ["organize", "proofread", "format"]
done = {"organize"}
limit = 1
pending = [name for name in plan if name not in done]
for name in pending[:limit]:
    done.add(name)
left = [name for name in plan if name not in done]
print("more work" if left else "done", left)

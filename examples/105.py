plan = ["整理", "校对", "排版"]
done = {"整理"}
limit = 1
pending = [name for name in plan if name not in done]
for name in pending[:limit]:
    done.add(name)
left = [name for name in plan if name not in done]
print("待续" if left else "完成", left)

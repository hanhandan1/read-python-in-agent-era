queue = ["find sources", "write summary"]
added = queue.append("verify")
task = queue.pop(0)
print(added, task, queue)

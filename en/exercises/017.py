queue = ["find sources", "write summary"]
added = queue.append("verify")
task = queue.pop()
print(added, task, queue)

current = 2
review = 2
reports = [("T", current, True), ("T", review, True)]
ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)
print("merge" if ok else "review again")

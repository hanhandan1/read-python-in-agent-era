from difflib import unified_diff
before = ["def allow(n):", "    return n <= 3"]
after = ["def allow(n):", "    return n <= 4"]
patch = unified_diff(before, after, "old.py", "new.py", lineterm="")
for line in patch:
    print(line)

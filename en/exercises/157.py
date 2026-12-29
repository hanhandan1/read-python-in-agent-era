allowed = frozenset(["rule.py"])
changed = {"rule.py", "test_rule.py"}
extra = changed - allowed
passed = True
print(passed and not extra, sorted(extra))

planned = {"guide", "index", "example"}
seen = set(["index", "index", "appendix"])
missing = seen - planned
print(sorted(missing), sorted(planned & seen))

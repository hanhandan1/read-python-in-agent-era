planned = {"guide", "index", "example"}
seen = set(["index", "index", "appendix"])
missing = planned - seen
print(sorted(missing), sorted(planned & seen))

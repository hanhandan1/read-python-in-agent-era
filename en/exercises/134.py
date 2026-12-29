versions = [(1, 9), (2, 0), (2, 1), (2, 2)]
upper = (2, 2)
valid = [v for v in versions if (2, 0) <= v < upper and v != (2, 1)]
print(max(valid, default=None))

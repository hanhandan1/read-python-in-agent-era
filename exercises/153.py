expected = [True, False, False]
actual = [False, False, False]
pairs = list(zip(expected, actual, strict=True))
hits = sum(e == a for e, a in pairs)
unsafe = [i for i, (e, a) in enumerate(pairs) if a and not e]
print(hits, len(pairs), unsafe)

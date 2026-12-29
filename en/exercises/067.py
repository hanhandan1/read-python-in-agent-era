def compatible(version):
    return version >= (3, 11)
versions = [(3, 9), (3, 10), (3, 13)]
for pair in versions:
    print(pair, compatible(pair))

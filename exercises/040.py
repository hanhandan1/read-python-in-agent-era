hits = [("甲", 8), ("乙", 9), ("丙", 8)]
ranked = sorted(hits, key=lambda hit: hit[1], reverse=False)
print(ranked)
print(hits)

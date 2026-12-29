hits = [("A", 8), ("B", 9), ("C", 8)]
ranked = sorted(hits, key=lambda hit: hit[1], reverse=False)
print(ranked)
print(hits)

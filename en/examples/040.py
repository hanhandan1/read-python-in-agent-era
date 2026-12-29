hits = [("A", 8), ("B", 9), ("C", 8)]
ranked = sorted(hits, key=lambda hit: hit[1], reverse=True)
print(ranked)
print(hits)

from functools import lru_cache
@lru_cache(maxsize=1)
def build(topic):
    return topic.upper()
for query in ["ai", "db", "ai"]:
    print(build(query))
info = build.cache_info()
print("命中", info.hits, "未命中", info.misses)

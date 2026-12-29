from functools import lru_cache
@lru_cache(maxsize=1)
def build(topic):
    return topic.upper()
for query in ["ai", "db", "ai"]:
    print(build(query))
info = build.cache_info()
print("hits", info.hits, "misses", info.misses)

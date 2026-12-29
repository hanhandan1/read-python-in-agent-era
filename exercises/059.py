from typing import TypedDict, NotRequired
class Hit(TypedDict):
    title: str
    source: NotRequired[str]
hit: Hit = {"title": "海", "source": ""}
print(hit["title"], hit.get("source", "来源未知"))

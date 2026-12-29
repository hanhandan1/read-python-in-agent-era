from typing import TypedDict, NotRequired
class Hit(TypedDict):
    title: str
    source: NotRequired[str]
hit: Hit = {"title": "Sea", "source": ""}
print(hit["title"], hit.get("source", "unknown source"))

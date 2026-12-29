from typing import TypeVar
T = TypeVar("T")
def first(items: list[T]) -> T:
    return items[0]
pages = [7, 8]
labels = ["目录", "正文"]
print(first(pages) + 1, first(labels))

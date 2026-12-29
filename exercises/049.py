from abc import ABC, abstractmethod
from inspect import isabstract
class Tool(ABC):
    @abstractmethod
    def run(self):
        raise NotImplementedError
class Search(Tool):
    def search(self):
        return "索引已查"
print("缺少实现" if isabstract(Search) else Search().run())

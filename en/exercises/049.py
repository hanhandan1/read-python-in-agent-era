from abc import ABC, abstractmethod
from inspect import isabstract
class Tool(ABC):
    @abstractmethod
    def run(self):
        raise NotImplementedError
class Search(Tool):
    def search(self):
        return "index checked"
print("missing implementation" if isabstract(Search) else Search().run())

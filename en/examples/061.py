from typing import Protocol
class Reader(Protocol):
    def read(self) -> str:
        ...
class Sample:
    def read(self) -> str:
        return "  notes  "
def count(reader: Reader) -> int:
    return len(reader.read().strip())
print(count(Sample()))

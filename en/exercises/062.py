from dataclasses import dataclass, field
@dataclass
class Plan:
    name: str
    steps: list[str] = field(default_factory=list)
a = Plan(name="A")
b = Plan(name="B", steps=a.steps)
a.steps.append("retrieve")
print(a, b)

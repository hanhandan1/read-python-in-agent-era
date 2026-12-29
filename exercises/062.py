from dataclasses import dataclass, field
@dataclass
class Plan:
    name: str
    steps: list[str] = field(default_factory=list)
a = Plan(name="甲")
b = Plan(name="乙", steps=a.steps)
a.steps.append("检索")
print(a, b)

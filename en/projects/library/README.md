[简体中文](../../../projects/library/README.md) · [Contents](../../SUMMARY.md)

# Library assistant

Compare keyword extraction in chapter 126 with full-topic matching here. Follow “night return” through main, answer and propose. Verify that execution stops before search.

A keyword search could silently discard the time constraint in night return. Accept a small controlled vocabulary and ask for clarification on unknown questions. No external model, key or account is involved.

## Run from en/projects/library

```powershell
python main.py "Sunday return"
python main.py "night return"
python main.py roster
python main.py "weekend replacement"
python main.py replacement --budget 0
python -m unittest -v
```

```text
[R1]weekend self-service returns
please use a supported topic
no evidence
no evidence
no search budget
```

The final command runs five test methods. Read the first mismatched expectation before changing a rule.

```mermaid
flowchart LR
    N0["Question"] --> N1["Budget"] --> N2["Proposal"] --> N3["Validate topic"] --> N4["Filter public data"] --> N5["Count matches"] --> N6["Quote or abstain"]
```

## [main.py](main.py)

ArgumentParser reads one optional question and a numeric budget. Quotation marks keep multiword questions together. The entry guard calls main only for direct execution.

```python
from argparse import ArgumentParser
from agent import answer


def main():
    parser = ArgumentParser(description="Search public library rules")
    parser.add_argument("question", nargs="?", default="Sunday return")
    parser.add_argument("--budget", type=int, default=1)
    args = parser.parse_args()
    print(answer(args.question, args.budget))


if __name__ == "__main__":
    main()
```

## [agent.py](agent.py)

TOPICS maps complete normalized questions to required terms. propose never executes the tool. answer checks budget before consulting policy. Exact keys reject an extra scope. Recompute the normalized question to detect a substituted topic. Zero results require abstention. Multiple results need version review. Only one permits quotation.

```python
from tools import search


TOPICS = {
    "weekend return": ("weekend", "return"),
    "return": ("return",),
    "replacement": ("replacement",),
    "roster": ("roster",),
    "weekend replacement": ("weekend", "replacement"),
}


def normalize(question):
    return question.strip().replace("Sunday", "weekend")


def propose(question):
    text = normalize(question)
    if text not in TOPICS:
        return None
    return {"name": "search", "topic": text}


def answer(question, budget=1, decide=propose):
    if type(budget) is not int or budget < 1:
        return "no search budget"
    request = decide(question)
    if request is None:
        return "please use a supported topic"
    if type(request) is not dict or set(request) != {"name", "topic"}:
        return "request denied"
    topic = request["topic"]
    if request["name"] != "search" or type(topic) is not str or topic not in TOPICS:
        return "request denied"
    if topic != normalize(question):
        return "topic mismatch"
    hits = search(TOPICS[topic])
    if not hits:
        return "no evidence"
    if len(hits) > 1:
        return "check versions"
    key, text = hits[0]
    return f"[{key}]{text}"
```

## [tools.py](tools.py)

Reject empty terms before all, which would otherwise accept every record. Filter scope before matching and require every term in the same text. Pair each quotation with its source ID.

```python
ROWS = (
    ("R1", "public", "weekend self-service returns"),
    ("R2", "internal", "roster"),
    ("R3", "public", "replacement at front desk"),
)


def search(terms):
    if not terms:
        return []
    hits = []
    for key, scope, text in ROWS:
        if scope != "public":
            continue
        if all(term in text for term in terms):
            hits.append((key, text))
    return hits
```

## [test_agent.py](test_agent.py)

Check ordinary cases and access controls. A wrapping mock counts real calls without changing the result. Replace the policy to test unexpected actions, extra fields and topic substitution. Temporarily patch the catalog to force a conflict.

```python
import unittest
from unittest.mock import patch
from agent import answer
from tools import search


class LibraryTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(answer(" Sunday return "), "[R1]weekend self-service returns")
        self.assertEqual(answer("replacement"), "[R3]replacement at front desk")
        self.assertEqual(answer("weekend replacement"), "no evidence")
        self.assertEqual(answer("night return"), "please use a supported topic")

    def test_visibility(self):
        self.assertEqual(search(("roster",)), [])
        self.assertEqual(answer("roster"), "no evidence")
        self.assertEqual(search(()), [])

    def test_limits(self):
        with patch("agent.search", wraps=search) as tool:
            self.assertEqual(answer("return", 0), "no search budget")
            tool.assert_not_called()
            answer("return", 5)
            tool.assert_called_once_with(("return",))

    def test_requests(self):
        def bad(q):
            return {"name": "edit", "topic": q}
        self.assertEqual(answer("return", decide=bad), "request denied")
        def extra(q):
            return {"name": "search", "topic": q, "scope": "internal"}
        self.assertEqual(answer("return", decide=extra), "request denied")
        def wrong(q):
            return {"name": "search", "topic": "replacement"}
        self.assertEqual(answer("return", decide=wrong), "topic mismatch")

    def test_conflict(self):
        rows = (("R1", "public", "weekend return"), ("R4", "public", "weekend returns paused"))
        with patch("tools.ROWS", rows):
            self.assertEqual(answer("weekend return"), "check versions")


if __name__ == "__main__":
    unittest.main()
```

## Change one condition

Replace all with any on paper. A weekend replacement now admits a rule about weekends and another about replacements. Neither supports both conditions. Keep the negative case, test a conflict separately and preserve access filtering. Before real deployment, source identity from trusted authentication, version the catalog and log only the minimum audit fields.

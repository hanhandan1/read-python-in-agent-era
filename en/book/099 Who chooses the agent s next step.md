[简体中文](../../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 098](098%20Checking%20structured%20output.md) · [100 →](100%20Where%20does%20a%20model%20call%20begin%20and%20end.md)

Part 15 · Tool calls and the agent loop · 99 / 158

# 099　Who chooses the agent’s next step?

Before you start · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [094 Inspecting the prompt before sending it](094%20Inspecting%20the%20prompt%20before%20sending%20it.md)

> Track model proposals and program actions separately. The host produces side effects when it executes a tool.

```mermaid
flowchart LR
    N0["Receive task"] --> N1["Model proposal"] --> N2["Check access and inputs"] --> N3["Run tool"] --> N4["Return result"]
```

An agent alternates between deciding and observing. Which line actually acquires evidence? The host can perform real operations while the policy chooses what to request. An observation carries information back into the next decision.

## Predict the output

[Source](../examples/099.py) · [Replay guide](../visualizations/README.md)

```python
pages = {"decorators": 42}
topic = "decorators"
observations = []
for step in range(2):
    action = "TOC" if not observations else "answer"
    if action == "answer":
        print(observations[-1])
        break
    observations.append(pages.get(topic, "unlisted"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`pages = {"decorators": 42}`|Provide a tiny index.|
|2|`topic = "decorators"`|Select a topic.|
|3|`observations = []`|Begin without evidence.|
|4|`for step in range(2):`|Allow two turns.|
|5|`action = "TOC" if not observations else "answer"`|An empty list means no lookup yet. Even a single “unlisted” item makes the list nonempty and selects the answer branch.|
|6|`if action == "answer":`|Recognize the final action.|
|7|`print(observations[-1])`|Show the latest observation.|
|8|`break`|Stop after answering.|
|9|`observations.append(pages.get(topic, "unlisted"))`|Otherwise perform the lookup and store its result.|

**Output**

```text
42
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 9 → 4 → 5 → 6 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

This deterministic policy requests a lookup when memory is empty and answers on the next turn. The iteration cap limits work independently of the policy.

## What changes in this version?

What if the topic is unknown?　[Exercise](../exercises/099.py)

```python
pages = {"decorators": 42}
topic = "comprehensions"
observations = []
for step in range(2):
    action = "TOC" if not observations else "answer"
    if action == "answer":
        print(observations[-1])
        break
    observations.append(pages.get(topic, "unlisted"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-topic = "decorators"
+topic = "comprehensions"
```

```text
unlisted
```

The lookup stores the fallback as an observation. The next turn reports it without inventing a page.

`1 → 2 → 3 → 4 → 5 → 6 → 9 → 4 → 5 → 6 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`pages = {"decorators": 42}`|Provide a tiny index.|
|2|`topic = "comprehensions"`|The lookup stores the fallback as an observation. The next turn reports it without inventing a page.|
|3|`observations = []`|Begin without evidence.|
|4|`for step in range(2):`|Allow two turns.|
|5|`action = "TOC" if not observations else "answer"`|An empty list means no lookup yet. Even a single “unlisted” item makes the list nonempty and selects the answer branch.|
|6|`if action == "answer":`|Recognize the final action.|
|7|`print(observations[-1])`|Show the latest observation.|
|8|`break`|Stop after answering.|
|9|`observations.append(pages.get(topic, "unlisted"))`|Otherwise perform the lookup and store its result.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

For a missing topic, write down observations after the first turn. Will the second turn look up the topic again or print “unlisted”? Find the condition that decides.

[Workshop](../appendix/studio.md) · 009 When does a proposal become an action?

---

[简体中文](../../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · [Contents](../SUMMARY.md) · [← 098](098%20Checking%20structured%20output.md) · [100 →](100%20Where%20does%20a%20model%20call%20begin%20and%20end.md)

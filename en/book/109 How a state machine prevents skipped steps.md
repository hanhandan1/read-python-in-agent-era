[简体中文](../../book/109%20%E7%8A%B6%E6%80%81%E6%9C%BA%E4%B8%8E%E7%8A%B6%E6%80%81%E8%BD%AC%E7%A7%BB.md) · [Contents](../SUMMARY.md) · [← 108](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · [110 →](110%20What%20agents%20pass%20to%20one%20another.md)

Part 16 · Retrieval, memory and workflows · 109 / 158

# 109　How a state machine prevents skipped steps

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [022 Which matching rule wins?](022%20Which%20matching%20rule%20wins.md)

Can a draft be published immediately after submission? Look up each transition by two keys. A state records where a process is now. An event requests a transition. The same event can be legal in one state and invalid in another.

## Predict the output

[Source](../examples/109.py) · [Replay guide](../visualizations/README.md)

```python
routes = {("draft", "submit"): "in review", ("in review", "PASS"): "approved", ("approved", "publish"): "published"}
state = "draft"
events = ["submit", "publish"]
for event in events:
    target = routes.get((state, event))
    if target is None:
        print("denied", event)
        break
    state = target
print("current", state)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`routes = {("draft", "submit"): "in review", ("in review", "PASS"): "approved", ("approved", "publish"): "published"}`|List allowed transitions.|
|2|`state = "draft"`|Start in draft.|
|3|`events = ["submit", "publish"]`|Supply an event sequence.|
|4|`for event in events:`|Process events in order.|
|5|`target = routes.get((state, event))`|Search by current state and event.|
|6|`if target is None:`|Detect a missing edge.|
|7|`print("denied", event)`|Identify the rejected event.|
|8|`break`|Stop before updating.|
|9|`state = target`|Commit a valid transition.|
|10|`print("current", state)`|Report the last state.|

**Output**

```text
denied publish
current in review
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 9 → 4 → 5 → 6 → 7 → 8 → 10`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

## Why it works

A state machine permits only explicit state and event pairs. On rejection the last valid state remains available for diagnosis.

## What changes in this version?

Why does adding approval unlock publication?　[Exercise](../exercises/109.py)

```python
routes = {("draft", "submit"): "in review", ("in review", "PASS"): "approved", ("approved", "publish"): "published"}
state = "draft"
events = ["submit", "PASS", "publish"]
for event in events:
    target = routes.get((state, event))
    if target is None:
        print("denied", event)
        break
    state = target
print("current", state)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-events = ["submit", "publish"]
+events = ["submit", "PASS", "publish"]
```

```text
current published
```

PASS moves the draft from review to approved. The publish transition exists from that state.

`1 → 2 → 3 → 4 → 5 → 6 → 9 → 4 → 5 → 6 → 9 → 4 → 5 → 6 → 9 → 4 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`routes = {("draft", "submit"): "in review", ("in review", "PASS"): "approved", ("approved", "publish"): "published"}`|List allowed transitions.|
|2|`state = "draft"`|Start in draft.|
|3|`events = ["submit", "PASS", "publish"]`|PASS moves the draft from review to approved. The publish transition exists from that state.|
|4|`for event in events:`|Process events in order.|
|5|`target = routes.get((state, event))`|Search by current state and event.|
|6|`if target is None:`|Detect a missing edge.|
|7|`print("denied", event)`|Identify the rejected event.|
|8|`break`|Stop before updating.|
|9|`state = target`|Commit a valid transition.|
|10|`print("current", state)`|Report the last state.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

</details>

## Independent review

Try publishing without approval. Check whether the rejected transition preserves state.

[Workshop](../appendix/studio.md) · 105 Is the shortcut permitted?

---

[简体中文](../../book/109%20%E7%8A%B6%E6%80%81%E6%9C%BA%E4%B8%8E%E7%8A%B6%E6%80%81%E8%BD%AC%E7%A7%BB.md) · [Contents](../SUMMARY.md) · [← 108](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · [110 →](110%20What%20agents%20pass%20to%20one%20another.md)

[简体中文](../../book/103%20%E8%B0%83%E7%94%A8%E7%BC%96%E5%8F%B7%E4%B8%8E%E7%BB%93%E6%9E%9C%E5%9B%9E%E5%A1%AB.md) · [Contents](../SUMMARY.md) · [← 102](102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · [104 →](104%20Tracing%20MCP%20messages%20to%20a%20tool.md)

Part 15 · Tool calls and the agent loop · 103 / 158

# 103　Why a tool result needs a call ID

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [102 Resolving a tool name to a function](102%20Resolving%20a%20tool%20name%20to%20a%20function.md)

Tool responses can arrive in reverse order. Match each answer to its original question. A call ID connects one specific request with its response. A tool name alone is insufficient if two concurrent calls use the same tool.

## Predict the output

[Source](../examples/103.py) · [Replay guide](../visualizations/README.md)

```python
requests = [("a", "author"), ("b", "year")]
returns = [("b", "2025"), ("a", "editors")]
by_id = dict(returns)
for call_id, field in requests:
    value = by_id.get(call_id, "pending")
    print(field, value)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`requests = [("a", "author"), ("b", "year")]`|Assign IDs to requests.|
|2|`returns = [("b", "2025"), ("a", "editors")]`|Receive responses out of order.|
|3|`by_id = dict(returns)`|Index responses by ID.|
|4|`for call_id, field in requests:`|Walk the original requests.|
|5|`value = by_id.get(call_id, "pending")`|Look up or mark pending.|
|6|`print(field, value)`|Display the corresponding field.|

**Output**

```text
author editors
year 2025
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 6 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `field`　Customize one dataclass field. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

A dictionary keyed by unique call IDs decouples arrival order from presentation. Reject duplicate IDs before building such a mapping in a real client.

## What changes in this version?

Does the year slide into the absent author's place?　[Exercise](../exercises/103.py)

```python
requests = [("a", "author"), ("b", "year")]
returns = [("b", "2025")]
by_id = dict(returns)
for call_id, field in requests:
    value = by_id.get(call_id, "pending")
    print(field, value)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-returns = [("b", "2025"), ("a", "editors")]
+returns = [("b", "2025")]
```

```text
author pending
year 2025
```

The missing ID gets pending. The year stays associated with b.

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 6 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`requests = [("a", "author"), ("b", "year")]`|Assign IDs to requests.|
|2|`returns = [("b", "2025")]`|The missing ID gets pending. The year stays associated with b.|
|3|`by_id = dict(returns)`|Index responses by ID.|
|4|`for call_id, field in requests:`|Walk the original requests.|
|5|`value = by_id.get(call_id, "pending")`|Look up or mark pending.|
|6|`print(field, value)`|Display the corresponding field.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `field`　Customize one dataclass field. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Drop one result. Confirm the other is never assigned to the wrong request.

[Workshop](../appendix/studio.md) · 100 Why attach a call ID?

---

[简体中文](../../book/103%20%E8%B0%83%E7%94%A8%E7%BC%96%E5%8F%B7%E4%B8%8E%E7%BB%93%E6%9E%9C%E5%9B%9E%E5%A1%AB.md) · [Contents](../SUMMARY.md) · [← 102](102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · [104 →](104%20Tracing%20MCP%20messages%20to%20a%20tool.md)

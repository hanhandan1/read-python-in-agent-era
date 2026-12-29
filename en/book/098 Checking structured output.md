[简体中文](../../book/098%20%E7%BB%93%E6%9E%84%E5%8C%96%E8%BE%93%E5%87%BA%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 097](097%20How%20embedding%20directions%20capture%20similarity.md) · [099 →](099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

Part 14 · What the model sees · 98 / 158

# 098　Checking structured output

Before you start · [063 Validating an unknown page count](063%20Validating%20an%20unknown%20page%20count.md) · [073 What do the quotes in JSON contain?](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

A model produces valid JSON for a schedule. Does that guarantee a usable day count? A structured reply first has to parse. Next the required fields must have the right types and satisfy business constraints.

## Predict the output

[Source](../examples/098.py) · [Replay guide](../visualizations/README.md)

```python
import json
raw = '{"days": 3}'
data = json.loads(raw)
days = data.get("days") if isinstance(data, dict) else None
valid = type(days) is int and 1 <= days <= 7
print("ready to schedule" if valid else "review")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load the decoder.|
|2|`raw = '{"days": 3}'`|Supply a textual response.|
|3|`data = json.loads(raw)`|Parse one document.|
|4|`days = data.get("days") if isinstance(data, dict) else None`|Extract days only from a mapping.|
|5|`valid = type(days) is int and 1 <= days <= 7`|Require an integer from one through seven.|
|6|`print("ready to schedule" if valid else "review")`|Choose scheduling or review.|

**Output**

```text
ready to schedule
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Parse the syntax, verify the top-level shape, then check exact type and bounds. A Boolean can pass a loose integer check.

## What changes in this version?

Where is JSON true stopped?　[Exercise](../exercises/098.py)

```python
import json
raw = '{"days": true}'
data = json.loads(raw)
days = data.get("days") if isinstance(data, dict) else None
valid = type(days) is int and 1 <= days <= 7
print("ready to schedule" if valid else "review")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-raw = '{"days": 3}'
+raw = '{"days": true}'
```

```text
review
```

It decodes to a Python Boolean. The exact integer test fails before the range comparison.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load the decoder.|
|2|`raw = '{"days": true}'`|It decodes to a Python Boolean. The exact integer test fails before the range comparison.|
|3|`data = json.loads(raw)`|Parse one document.|
|4|`days = data.get("days") if isinstance(data, dict) else None`|Extract days only from a mapping.|
|5|`valid = type(days) is int and 1 <= days <= 7`|Require an integer from one through seven.|
|6|`print("ready to schedule" if valid else "review")`|Choose scheduling or review.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Does a model know local file contents?

<details><summary>Suggested approach</summary>

Inspect supplied text and authorized tool results. A filename alone provides no contents.

</details>

## Independent review

Send a valid JSON true as a duration. Check that booleans are rejected.

[Workshop](../appendix/studio.md) · 094 Where is malformed output rejected?

---

[简体中文](../../book/098%20%E7%BB%93%E6%9E%84%E5%8C%96%E8%BE%93%E5%87%BA%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 097](097%20How%20embedding%20directions%20capture%20similarity.md) · [099 →](099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

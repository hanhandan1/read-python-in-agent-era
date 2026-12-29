[简体中文](../../book/125%20%E9%A6%86%E8%A7%84%E5%8E%9F%E6%96%87%E5%BC%95%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 124](124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md) · [126 →](126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

Part 18 · From snippets to a working project · 125 / 158

# 125　Library assistant 6 · Citing the exact sentence

Before you start · [108 Tracing a citation to the original sentence](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · [124 Library assistant 5 · Calling a restricted search tool](124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md)

An earlier search selected an ID. Verify that the approved source still exists before quoting it. An ID selected earlier might no longer resolve to a valid record. Carry the identifier through the pipeline and retrieve the approved wording at response time.

## Predict the output

[Source](../examples/125.py) · [Replay guide](../visualizations/README.md)

```python
def answer(keys, catalog):
    if not keys:
        return "no evidence"
    if len(keys) != 1:
        return "check versions"
    key = keys[0]
    text = catalog.get(key)
    if not text:
        return "source expired"
    return f"From [{key}]: {text}."
public = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
print(answer(["R3"], public))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def answer(keys, catalog):`|Receive candidate IDs and the current catalog.|
|2|`if not keys:`|Check for no matches.|
|3|`return "no evidence"`|Report missing evidence.|
|4|`if len(keys) != 1:`|Check for ambiguity.|
|5|`return "check versions"`|Request a version check.|
|6|`key = keys[0]`|Select the sole ID.|
|7|`text = catalog.get(key)`|Resolve it again.|
|8|`if not text:`|Detect missing or empty text.|
|9|`return "source expired"`|Report expiration.|
|10|`return f"From [{key}]: {text}."`|Format the ID with current text.|
|11|`public = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Supply public records.|
|12|`print(answer(["R3"], public))`|Request one reference.|

**Output**

```text
From [R3]: replacement at front desk.
```

<details><summary>Main-thread line events</summary>

`1 → 11 → 12 → 2 → 4 → 6 → 7 → 8 → 10`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `keys`　View the mapping's keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Use the current catalog to obtain exact text. An identifier alone cannot establish that a source is still valid. Handle absence, ambiguity and expiration separately.

## What changes in this version?

What should happen to an obsolete R9 reference?　[Exercise](../exercises/125.py)

```python
def answer(keys, catalog):
    if not keys:
        return "no evidence"
    if len(keys) != 1:
        return "check versions"
    key = keys[0]
    text = catalog.get(key)
    if not text:
        return "source expired"
    return f"From [{key}]: {text}."
public = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
print(answer(["R9"], public))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -12 +12 @@
-print(answer(["R3"], public))
+print(answer(["R9"], public))
```

```text
source expired
```

The list has exactly one ID but lookup finds no current text. The expired-source branch prevents a fabricated quote.

`1 → 11 → 12 → 2 → 4 → 6 → 7 → 8 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`def answer(keys, catalog):`|Receive candidate IDs and the current catalog.|
|2|`if not keys:`|Check for no matches.|
|3|`return "no evidence"`|Report missing evidence.|
|4|`if len(keys) != 1:`|Check for ambiguity.|
|5|`return "check versions"`|Request a version check.|
|6|`key = keys[0]`|Select the sole ID.|
|7|`text = catalog.get(key)`|Resolve it again.|
|8|`if not text:`|Detect missing or empty text.|
|9|`return "source expired"`|Report expiration.|
|10|`return f"From [{key}]: {text}."`|Format the ID with current text.|
|11|`public = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Supply public records.|
|12|`print(answer(["R9"], public))`|The list has exactly one ID but lookup finds no current text. The expired-source branch prevents a fabricated quote.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `keys`　View the mapping's keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Request an unknown source ID and check for invented text.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/125%20%E9%A6%86%E8%A7%84%E5%8E%9F%E6%96%87%E5%BC%95%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 124](124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md) · [126 →](126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

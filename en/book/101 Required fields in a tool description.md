[简体中文](../../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md) · [Contents](../SUMMARY.md) · [← 100](100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [102 →](102%20Resolving%20a%20tool%20name%20to%20a%20function.md)

Part 15 · Tool calls and the agent loop · 101 / 158

# 101　Required fields in a tool description

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [098 Checking structured output](098%20Checking%20structured%20output.md)

A schema names two fields. Must every call supply both? A tool description can state a field's type without making it mandatory. Check for presence, then validate the value and the permitted operation.

## Predict the output

[Source](../examples/101.py) · [Replay guide](../visualizations/README.md)

```python
schema = {"type": "object", "required": ["title"]}
schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}
args = {"title": "algorithm notes"}
missing = [key for key in schema["required"] if key not in args]
print("missing fields", missing)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`schema = {"type": "object", "required": ["title"]}`|Declare one mandatory key.|
|2|`schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}`|Describe two field types.|
|3|`args = {"title": "algorithm notes"}`|Provide a title alone.|
|4|`missing = [key for key in schema["required"] if key not in args]`|Collect absent mandatory keys.|
|5|`print("missing fields", missing)`|Report the list.|

**Output**

```text
missing fields []
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Properties describe allowed shapes for known keys. Required lists the keys that must exist. This small check covers presence only, leaving type and unknown-field policy for a validator.

## What changes in this version?

What makes page compulsory?　[Exercise](../exercises/101.py)

```python
schema = {"type": "object", "required": ["title", "page"]}
schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}
args = {"title": "algorithm notes"}
missing = [key for key in schema["required"] if key not in args]
print("missing fields", missing)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-schema = {"type": "object", "required": ["title"]}
+schema = {"type": "object", "required": ["title", "page"]}
```

```text
missing fields ['page']
```

Adding page to required exposes its absence. Describing its type alone never required it.

`1 → 2 → 3 → 4 → 4 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`schema = {"type": "object", "required": ["title", "page"]}`|Adding page to required exposes its absence. Describing its type alone never required it.|
|2|`schema["properties"] = {"title": {"type": "string"}, "page": {"type": "integer"}}`|Describe two field types.|
|3|`args = {"title": "algorithm notes"}`|Provide a title alone.|
|4|`missing = [key for key in schema["required"] if key not in args]`|Collect absent mandatory keys.|
|5|`print("missing fields", missing)`|Report the list.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Reject missing required fields before invoking an updated tool.

[Workshop](../appendix/studio.md) · 098 Can a required argument be omitted?

---

[简体中文](../../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md) · [Contents](../SUMMARY.md) · [← 100](100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [102 →](102%20Resolving%20a%20tool%20name%20to%20a%20function.md)

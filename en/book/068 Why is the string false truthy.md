[简体中文](../../book/068%20%E7%8E%AF%E5%A2%83%E5%8F%98%E9%87%8F%E8%A7%A3%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 067](067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md) · [069 →](069%20Which%20configuration%20takes%20precedence.md)

Part 10 · Modules, entry points and configuration · 68 / 158

# 068　Why is the string "false" truthy?

Before you start · [013 How a default turns zero retries into three](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

Environment variables arrive as strings. A nonempty spelling of false is still truthy. An environment variable can be absent, empty or filled with unexpected text. Distinguish these states before interpreting the setting.

## Predict the output

[Source](../examples/068.py) · [Replay guide](../visualizations/README.md)

```python
env = {"VERBOSE": " False "}
raw = env.get("VERBOSE", "false")
key = raw.strip().lower()
enabled = {"true": True, "false": False}[key]
print(bool(raw), enabled)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`env = {"VERBOSE": " False "}`|Simulate the environment.|
|2|`raw = env.get("VERBOSE", "false")`|Read with a textual fallback.|
|3|`key = raw.strip().lower()`|Normalize the key.|
|4|`enabled = {"true": True, "false": False}[key]`|Translate known spellings into Booleans.|
|5|`print(bool(raw), enabled)`|Compare raw and parsed truth.|

**Output**

```text
True False
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `lower`　Return lowercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

Trim whitespace, normalize case and use an explicit mapping. An unknown spelling raises a lookup error here, which is preferable to silently enabling a feature.

## What changes in this version?

Does changing the text affect both tests?　[Exercise](../exercises/068.py)

```python
env = {"VERBOSE": " TRUE "}
raw = env.get("VERBOSE", "false")
key = raw.strip().lower()
enabled = {"true": True, "false": False}[key]
print(bool(raw), enabled)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-env = {"VERBOSE": " False "}
+env = {"VERBOSE": " TRUE "}
```

```text
True True
```

The raw string stays nonempty in both runs. Only the parsed flag changes to True.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`env = {"VERBOSE": " TRUE "}`|The raw string stays nonempty in both runs. Only the parsed flag changes to True.|
|2|`raw = env.get("VERBOSE", "false")`|Read with a textual fallback.|
|3|`key = raw.strip().lower()`|Normalize the key.|
|4|`enabled = {"true": True, "false": False}[key]`|Translate known spellings into Booleans.|
|5|`print(bool(raw), enabled)`|Compare raw and parsed truth.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `lower`　Return lowercase text. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Textual False is nonempty. Define how to handle unknown spellings too.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/068%20%E7%8E%AF%E5%A2%83%E5%8F%98%E9%87%8F%E8%A7%A3%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 067](067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md) · [069 →](069%20Which%20configuration%20takes%20precedence.md)

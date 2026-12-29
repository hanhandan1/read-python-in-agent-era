[简体中文](../../book/074%20%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E5%88%86%E7%BB%84.md) · [Contents](../SUMMARY.md) · [← 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [075 →](075%20Why%20is%20the%20log%20message%20missing.md)

Part 11 · Files, text and the standard library · 74 / 158

# 074　Extracting an ID from a log with a regex

Before you start · [010 How many lines are in the log?](010%20How%20many%20lines%20are%20in%20the%20log.md) · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

Extract numeric IDs from a noisy log without swallowing letters or losing leading zeros. A regular expression describes which characters can match together. A capture group selects the part of the match the caller wants to keep.

## Predict the output

[Source](../examples/074.py) · [Replay guide](../visualizations/README.md)

```python
import re
line = "id=007 id=x id=42b id=8"
pattern = r"\bid=([0-9]+)\b"
ids = re.findall(pattern, line)
print(ids)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import re`|Import pattern matching.|
|2|`line = "id=007 id=x id=42b id=8"`|Include valid and misleading tokens.|
|3|`pattern = r"\bid=([0-9]+)\b"`|Require a complete numeric ID.|
|4|`ids = re.findall(pattern, line)`|Collect group matches.|
|5|`print(ids)`|Inspect the original digits.|

**Output**

```text
['007', '8']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `findall`　Collect nonoverlapping matches, returning captured groups when present. [↗ 074](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Word boundaries reject the digits followed by b. With one capturing group, findall returns just that group's text. A raw string preserves regex escapes.

## What changes in this version?

Why does the prefix reappear?　[Exercise](../exercises/074.py)

```python
import re
line = "id=007 id=x id=42b id=8"
pattern = r"\bid=[0-9]+\b"
ids = re.findall(pattern, line)
print(ids)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-pattern = r"\bid=([0-9]+)\b"
+pattern = r"\bid=[0-9]+\b"
```

```text
['id=007', 'id=8']
```

Removing the group changes what findall returns, even though the same two spans match.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import re`|Import pattern matching.|
|2|`line = "id=007 id=x id=42b id=8"`|Include valid and misleading tokens.|
|3|`pattern = r"\bid=[0-9]+\b"`|Removing the group changes what findall returns, even though the same two spans match.|
|4|`ids = re.findall(pattern, line)`|Collect group matches.|
|5|`print(ids)`|Inspect the original digits.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `findall`　Collect nonoverlapping matches, returning captured groups when present. [↗ 074](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Check whether extraction returns a capture group or the entire match.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/074%20%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E5%88%86%E7%BB%84.md) · [Contents](../SUMMARY.md) · [← 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [075 →](075%20Why%20is%20the%20log%20message%20missing.md)

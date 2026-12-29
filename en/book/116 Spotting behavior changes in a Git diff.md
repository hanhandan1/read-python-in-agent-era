[简体中文](../../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md) · [Contents](../SUMMARY.md) · [← 115](115%20Finding%20the%20error%20in%20a%20traceback.md) · [117 →](117%20Turning%20a%20bug%20into%20a%20regression%20test.md)

Part 17 · Reviewing changes and testing fixes · 116 / 158

# 116　Spotting behavior changes in a Git diff

Before you start · [012 Will a request at the limit pass?](012%20Will%20a%20request%20at%20the%20limit%20pass.md) · [113 Following calls from entry point to data source](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

A one-character patch changes who passes a limit. Read the old and new lines together. A diff shows which lines were removed, kept or added. Use behavior at the changed boundary to decide whether the edit fulfills the requirement.

## Predict the output

[Source](../examples/116.py) · [Replay guide](../visualizations/README.md)

```python
from difflib import unified_diff
before = ["def allow(n):", "    return n <= 3"]
after = ["def allow(n):", "    return n < 3"]
patch = unified_diff(before, after, "old.py", "new.py", lineterm="")
for line in patch:
    print(line)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from difflib import unified_diff`|Import the diff generator.|
|2|`before = ["def allow(n):", "    return n <= 3"]`|Record the original source lines.|
|3|`after = ["def allow(n):", "    return n < 3"]`|Describe the proposed change.|
|4|`patch = unified_diff(before, after, "old.py", "new.py", lineterm="")`|Name both sides and suppress extra terminators.|
|5|`for line in patch:`|Iterate the generated lines.|
|6|`print(line)`|Display the patch.|

**Output**

```text
--- old.py
+++ new.py
@@ -1,2 +1,2 @@
 def allow(n):
-    return n <= 3
+    return n < 3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `unified_diff`　Generate a line-oriented patch with context. [↗ 116](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Unified diff headers name files and ranges. A minus marks removed content and a plus marks added content. This example generates a comparison locally without changing Git.

## What changes in this version?

Which new case distinguishes a larger inclusive limit?　[Exercise](../exercises/116.py)

```python
from difflib import unified_diff
before = ["def allow(n):", "    return n <= 3"]
after = ["def allow(n):", "    return n <= 4"]
patch = unified_diff(before, after, "old.py", "new.py", lineterm="")
for line in patch:
    print(line)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-after = ["def allow(n):", "    return n < 3"]
+after = ["def allow(n):", "    return n <= 4"]
```

```text
--- old.py
+++ new.py
@@ -1,2 +1,2 @@
 def allow(n):
-    return n <= 3
+    return n <= 4
```

Four becomes valid under the second patch. Three remains valid relative to the original inclusive rule.

`1 → 2 → 3 → 4 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5 → 6 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`from difflib import unified_diff`|Import the diff generator.|
|2|`before = ["def allow(n):", "    return n <= 3"]`|Record the original source lines.|
|3|`after = ["def allow(n):", "    return n <= 4"]`|Four becomes valid under the second patch. Three remains valid relative to the original inclusive rule.|
|4|`patch = unified_diff(before, after, "old.py", "new.py", lineterm="")`|Name both sides and suppress extra terminators.|
|5|`for line in patch:`|Iterate the generated lines.|
|6|`print(line)`|Display the patch.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `unified_diff`　Generate a line-oriented patch with context. [↗ 116](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Changing both comparator and bound can widen acceptance. List new inputs.

[Workshop](../appendix/studio.md) · 111 Which symbol changes the behavior?

---

[简体中文](../../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md) · [Contents](../SUMMARY.md) · [← 115](115%20Finding%20the%20error%20in%20a%20traceback.md) · [117 →](117%20Turning%20a%20bug%20into%20a%20regression%20test.md)

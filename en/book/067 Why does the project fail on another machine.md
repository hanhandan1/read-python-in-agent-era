[简体中文](../../book/067%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E7%89%88%E6%9C%AC%E5%85%BC%E5%AE%B9.md) · [Contents](../SUMMARY.md) · [← 066](066%20What%20does%20the%20main%20guard%20prevent.md) · [068 →](068%20Why%20is%20the%20string%20false%20truthy.md)

Part 10 · Modules, entry points and configuration · 67 / 158

# 067　Why does the project fail on another machine?

Before you start · [007 From source code to bytecode](007%20From%20source%20code%20to%20bytecode.md) · [018 Why does a one-item tuple need a comma?](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

A project runs on one computer and fails on another. Start by checking the selected interpreter inside the virtual environment. A virtual environment isolates installed packages for an interpreter. Verify both the executable and its version before changing dependencies. A version is a sequence of components, not a decimal number.

## Predict the output

[Source](../examples/067.py) · [Replay guide](../visualizations/README.md)

```python
def compatible(version):
    return version >= (3, 10)
versions = [(3, 9), (3, 10), (3, 13)]
for pair in versions:
    print(pair, compatible(pair))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def compatible(version):`|Define the compatibility policy.|
|2|`return version >= (3, 10)`|Compare two integer components.|
|3|`versions = [(3, 9), (3, 10), (3, 13)]`|Include versions on both sides.|
|4|`for pair in versions:`|Visit each pair.|
|5|`print(pair, compatible(pair))`|Report the decision.|

**Output**

```text
(3, 9) False
(3, 10) True
(3, 13) True
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 5 → 2 → 4 → 5 → 2 → 4 → 5 → 2 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Compare numeric tuples in major then minor order. Text comparison would misleadingly put 3.10 before 3.9. An isolated package directory alone cannot upgrade Python.

## What changes in this version?

Which tested interpreter loses support?　[Exercise](../exercises/067.py)

```python
def compatible(version):
    return version >= (3, 11)
versions = [(3, 9), (3, 10), (3, 13)]
for pair in versions:
    print(pair, compatible(pair))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-    return version >= (3, 10)
+    return version >= (3, 11)
```

```text
(3, 9) False
(3, 10) False
(3, 13) True
```

The new floor excludes 3.10 in addition to 3.9. The 3.13 pair still passes.

`1 → 3 → 4 → 5 → 2 → 4 → 5 → 2 → 4 → 5 → 2 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`def compatible(version):`|Define the compatibility policy.|
|2|`return version >= (3, 11)`|The new floor excludes 3.10 in addition to 3.9. The 3.13 pair still passes.|
|3|`versions = [(3, 9), (3, 10), (3, 13)]`|Include versions on both sides.|
|4|`for pair in versions:`|Visit each pair.|
|5|`print(pair, compatible(pair))`|Report the decision.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Test a version requirement right at the interpreter boundary.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/067%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E7%89%88%E6%9C%AC%E5%85%BC%E5%AE%B9.md) · [Contents](../SUMMARY.md) · [← 066](066%20What%20does%20the%20main%20guard%20prevent.md) · [068 →](068%20Why%20is%20the%20string%20false%20truthy.md)

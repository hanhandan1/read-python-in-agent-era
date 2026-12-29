[简体中文](../../book/005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md) · [Contents](../SUMMARY.md) · [← 004](004%20Why%20does%20typing%203%20give%20us%2033.md) · [006 →](006%20Where%20does%20a%20script%20start.md)

Part 1 · From a script to its first output · 5 / 158

# 005　Tracing a tool back to its import

Before you start · [002 Reading a call from its parentheses](002%20Reading%20a%20call%20from%20its%20parentheses.md)

Thirteen records fit five to a page. Should the last three get a page of their own? Python ships with reusable modules called the standard library. The dot in math.ceil asks the module for one of its attributes. No separate package installation is necessary.

## Predict the output

[Source](../examples/005.py) · [Replay guide](../visualizations/README.md)

```python
import math
pages = math.ceil(13 / 5)
print(pages)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import math`|Bind the standard library module.|
|2|`pages = math.ceil(13 / 5)`|Divide first, then take the least integer at least that large.|
|3|`print(pages)`|Report the required page count.|

**Output**

```text
3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `ceil`　Round up to the smallest integer at least as large. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Follow the dot back to the imported math module. Rounding up includes a partially filled page. Ordinary rounding can lose a small remainder.

## What changes in this version?

What does rounding down omit?　[Exercise](../exercises/005.py)

```python
import math
pages = math.floor(13 / 5)
print(pages)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-pages = math.ceil(13 / 5)
+pages = math.floor(13 / 5)
```

```text
2
```

floor gives two full pages. The final three records get no page.

`1 → 2 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`import math`|Bind the standard library module.|
|2|`pages = math.floor(13 / 5)`|floor gives two full pages. The final three records get no page.|
|3|`print(pages)`|Report the required page count.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Split 11 tasks into batches of five. Which batch would rounding down lose?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md) · [Contents](../SUMMARY.md) · [← 004](004%20Why%20does%20typing%203%20give%20us%2033.md) · [006 →](006%20Where%20does%20a%20script%20start.md)

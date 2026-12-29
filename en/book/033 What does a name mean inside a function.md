[简体中文](../../book/033%20%E5%8F%98%E9%87%8F%E4%BD%9C%E7%94%A8%E5%9F%9F.md) · [Contents](../SUMMARY.md) · [← 032](032%20Checking%20every%20return%20path.md) · [034 →](034%20How%20a%20closure%20remembers%20the%20last%20call.md)

Part 5 · From arguments to return values · 33 / 158

# 033　What does a name mean inside a function?

Before you start · [003 What happens to the old value when a name changes?](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · [029 When does a function run?](029%20When%20does%20a%20function%20run.md)

A global mode and a local mode share a spelling. Which value reaches the report? A scope determines which binding a name refers to. In ordinary nested functions, inspect local names, enclosing function names, the module and then built-ins.

## Predict the output

[Source](../examples/033.py) · [Replay guide](../visualizations/README.md)

```python
mode = "concise"
prefix = "mode="
def describe():
    mode = "detailed"
    return prefix + mode
print(describe(), mode)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`mode = "concise"`|Choose a module default.|
|2|`prefix = "mode="`|Define a shared label.|
|3|`def describe():`|Create the reporting function.|
|4|`mode = "detailed"`|Shadow the global name locally.|
|5|`return prefix + mode`|Combine a global with a local.|
|6|`print(describe(), mode)`|Compare the report and the unchanged default.|

**Output**

```text
mode=detailed concise
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 6 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

An assignment inside this function makes mode local. The prefix is read from the surrounding module because the body never binds it.

## What changes in this version?

What if the assignment uses a different name?　[Exercise](../exercises/033.py)

```python
mode = "concise"
prefix = "mode="
def describe():
    option = "detailed"
    return prefix + mode
print(describe(), mode)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-    mode = "detailed"
+    option = "detailed"
```

```text
mode=concise concise
```

The expression still reads mode. Without a local binding it now finds the global concise value. The new option is unused.

`1 → 2 → 3 → 6 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`mode = "concise"`|Choose a module default.|
|2|`prefix = "mode="`|Define a shared label.|
|3|`def describe():`|Create the reporting function.|
|4|`option = "detailed"`|The expression still reads mode. Without a local binding it now finds the global concise value. The new option is unused.|
|5|`return prefix + mode`|Combine a global with a local.|
|6|`print(describe(), mode)`|Compare the report and the unchanged default.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Remove the same-name local assignment. Which scope now supplies the configuration?

[Workshop](../appendix/studio.md) · 054 Which scope owns this name?

---

[简体中文](../../book/033%20%E5%8F%98%E9%87%8F%E4%BD%9C%E7%94%A8%E5%9F%9F.md) · [Contents](../SUMMARY.md) · [← 032](032%20Checking%20every%20return%20path.md) · [034 →](034%20How%20a%20closure%20remembers%20the%20last%20call.md)

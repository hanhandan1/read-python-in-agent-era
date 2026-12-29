[简体中文](../../book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [030 →](030%20Matching%20positional%20and%20keyword%20arguments.md)

Part 5 · From arguments to return values · 29 / 158

# 029　When does a function run?

Before you start · [002 Reading a call from its parentheses](002%20Reading%20a%20call%20from%20its%20parentheses.md)

> Treat a function as a contract. Find its inputs, its return value and any changes it makes outside the function.

```mermaid
flowchart LR
    N0["Evaluate arguments"] --> N1["Bind parameters"] --> N2["Run the body"] --> N3["Return a result"] --> N4["Resume caller"]
```

A function definition appears before the start message. Does the cleaning message appear first? The names inside a definition are parameters. At a call, arguments are evaluated and bound to those names in a fresh local scope. The caller resumes when the function returns.

## Predict the output

[Source](../examples/029.py) · [Replay guide](../visualizations/README.md)

```python
def clean_title(text):
    print("cleaning")
    return text.strip()
print("start")
title = clean_title("  Q&A guide  ")
print(title)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def clean_title(text):`|Define one parameter.|
|2|`print("cleaning")`|Announce each real call.|
|3|`return text.strip()`|Return text without edge spaces.|
|4|`print("start")`|Start the top-level work.|
|5|`title = clean_title("  Q&A guide  ")`|Run the cleaner and retain its result.|
|6|`print(title)`|Display the returned title.|

**Output**

```text
start
cleaning
Q&A guide
```

<details><summary>Main-thread line events</summary>

`1 → 4 → 5 → 2 → 3 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

## Why it works

Executing def binds a function. Its body waits for a call. With nested calls the inner result becomes the outer argument.

## What changes in this version?

Why does the same clean title cost two messages?　[Exercise](../exercises/029.py)

```python
def clean_title(text):
    print("cleaning")
    return text.strip()
print("start")
title = clean_title(clean_title("  Q&A guide  "))
print(title)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-title = clean_title("  Q&A guide  ")
+title = clean_title(clean_title("  Q&A guide  "))
```

```text
start
cleaning
cleaning
Q&A guide
```

Each call runs the print even though trimming an already clean string leaves its value unchanged.

`1 → 4 → 5 → 2 → 3 → 2 → 3 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`def clean_title(text):`|Define one parameter.|
|2|`print("cleaning")`|Announce each real call.|
|3|`return text.strip()`|Return text without edge spaces.|
|4|`print("start")`|Start the top-level work.|
|5|`title = clean_title(clean_title("  Q&A guide  "))`|Each call runs the print even though trimming an already clean string leaves its value unchanged.|
|6|`print(title)`|Display the returned title.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

</details>

## Independent review

Clean the same input twice. Compare results and count any logging or billing side effects.

[Workshop](../appendix/studio.md) · 045 Does a definition run its body?

---

[简体中文](../../book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [030 →](030%20Matching%20positional%20and%20keyword%20arguments.md)

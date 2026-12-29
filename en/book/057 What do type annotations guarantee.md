[简体中文](../../book/057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md) · [Contents](../SUMMARY.md) · [← 056](056%20The%20special%20methods%20behind%20len%20and%20if.md) · [058 →](058%20Optional%20arguments%20and%20nullable%20values.md)

Part 9 · Type hints and data boundaries · 57 / 158

# 057　What do type annotations guarantee?

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md)

> Type hints express intent. For external data, find the statements that actually check the values.

```mermaid
flowchart LR
    N0["External data"] --> N1["Check fields"] --> N2["Convert or reject"] --> N3["Build object"] --> N4["Use data"]
```

An annotation promises an integer. Try passing digits inside quotes. A colon beside a parameter introduces its type hint. The arrow describes the expected result. Static checkers can find inconsistent calls before execution.

## Predict the output

[Source](../examples/057.py) · [Replay guide](../visualizations/README.md)

```python
def double(n: int) -> int:
    return n * 2
amount = "12"
result = double(amount)
print(result, type(result).__name__)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def double(n: int) -> int:`|Annotate input and result.|
|2|`return n * 2`|Use the runtime multiplication operation.|
|3|`amount = "12"`|Supply text despite the hint.|
|4|`result = double(amount)`|Capture the returned value.|
|5|`print(result, type(result).__name__)`|Inspect value and runtime type.|

**Output**

```text
1212 str
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 2 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

Ordinary Python calls do not enforce annotations. Multiplication uses the actual object's behavior, so a string repeats. Validate external input separately.

## What changes in this version?

What changes when the quotes disappear?　[Exercise](../exercises/057.py)

```python
def double(n: int) -> int:
    return n * 2
amount = 12
result = double(amount)
print(result, type(result).__name__)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-amount = "12"
+amount = 12
```

```text
24 int
```

Integer multiplication produces 24 of type int. The function itself is unchanged.

`1 → 3 → 4 → 2 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`def double(n: int) -> int:`|Annotate input and result.|
|2|`return n * 2`|Use the runtime multiplication operation.|
|3|`amount = 12`|Integer multiplication produces 24 of type int. The function itself is unchanged.|
|4|`result = double(amount)`|Capture the returned value.|
|5|`print(result, type(result).__name__)`|Inspect value and runtime type.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

Annotate an amount as int, pass text and locate actual enforcement.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md) · [Contents](../SUMMARY.md) · [← 056](056%20The%20special%20methods%20behind%20len%20and%20if.md) · [058 →](058%20Optional%20arguments%20and%20nullable%20values.md)

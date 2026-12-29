[简体中文](../../book/058%20%E5%8F%AF%E7%A9%BA%E7%B1%BB%E5%9E%8B%E4%B8%8E%E9%BB%98%E8%AE%A4%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 057](057%20What%20do%20type%20annotations%20guarantee.md) · [059 →](059%20Describing%20a%20dictionary%20with%20TypedDict.md)

Part 9 · Type hints and data boundaries · 58 / 158

# 058　Optional arguments and nullable values

Before you start · [014 Telling None, zero and the empty string apart](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md) · [057 What do type annotations guarantee?](057%20What%20do%20type%20annotations%20guarantee.md)

A timeout may be omitted, explicitly empty or exactly zero. Which inputs should get the default? A union type describes alternative values. The equals sign in a signature instead supplies a default when the caller leaves a parameter out.

## Predict the output

[Source](../examples/058.py) · [Replay guide](../visualizations/README.md)

```python
def wait_seconds(value: int | None = None) -> int:
    if value is None:
        return 30
    return value
print(wait_seconds(), wait_seconds(0), wait_seconds(5))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def wait_seconds(value: int \| None = None) -> int:`|Describe the union and default.|
|2|`if value is None:`|Detect the sentinel.|
|3|`return 30`|Return the fallback.|
|4|`return value`|Keep a supplied number.|
|5|`print(wait_seconds(), wait_seconds(0), wait_seconds(5))`|Compare omitted, zero and positive cases.|

**Output**

```text
30 0 5
```

<details><summary>Main-thread line events</summary>

`1 → 5 → 2 → 3 → 2 → 4 → 2 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

The union permits None in the type contract. The default makes omission possible. Identity testing preserves zero.

## What changes in this version?

What else does a broad falsy check replace?　[Exercise](../exercises/058.py)

```python
def wait_seconds(value: int | None = None) -> int:
    if not value:
        return 30
    return value
print(wait_seconds(), wait_seconds(0), wait_seconds(5))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-    if value is None:
+    if not value:
```

```text
30 30 5
```

It also substitutes thirty for an explicit zero. Five still passes unchanged.

`1 → 5 → 2 → 3 → 2 → 3 → 2 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`def wait_seconds(value: int \| None = None) -> int:`|Describe the union and default.|
|2|`if not value:`|It also substitutes thirty for an explicit zero. Five still passes unchanged.|
|3|`return 30`|Return the fallback.|
|4|`return value`|Keep a supplied number.|
|5|`print(wait_seconds(), wait_seconds(0), wait_seconds(5))`|Compare omitted, zero and positive cases.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

Test defaults with a valid zero. A truth test may be too broad.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/058%20%E5%8F%AF%E7%A9%BA%E7%B1%BB%E5%9E%8B%E4%B8%8E%E9%BB%98%E8%AE%A4%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 057](057%20What%20do%20type%20annotations%20guarantee.md) · [059 →](059%20Describing%20a%20dictionary%20with%20TypedDict.md)

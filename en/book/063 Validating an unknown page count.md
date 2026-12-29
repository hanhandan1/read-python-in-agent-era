[简体中文](../../book/063%20%E8%BE%93%E5%85%A5%E7%B1%BB%E5%9E%8B%E4%B8%8E%E8%8C%83%E5%9B%B4%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 062](062%20Where%20do%20dataclass%20methods%20come%20from.md) · [064 →](064%20Which%20name%20does%20import%20introduce.md)

Part 9 · Type hints and data boundaries · 63 / 158

# 063　Validating an unknown page count

Before you start · [012 Will a request at the limit pass?](012%20Will%20a%20request%20at%20the%20limit%20pass.md) · [058 Optional arguments and nullable values](058%20Optional%20arguments%20and%20nullable%20values.md)

A page count arrives from outside. Try a Boolean, digits in quotes, a small integer and an excessive integer. At an input boundary, begin with the widest plausible type. Narrow it in explicit steps before performing arithmetic or allocating resources.

## Predict the output

[Source](../examples/063.py) · [Replay guide](../visualizations/README.md)

```python
def parse_pages(value: object) -> int | None:
    if type(value) is not int:
        return None
    if 1 <= value <= 10:
        return value
    return None
print([parse_pages(x) for x in [True, "3", 3, 11]])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def parse_pages(value: object) -> int \| None:`|Accept an unknown value.|
|2|`if type(value) is not int:`|Demand the exact integer type.|
|3|`return None`|Reject incompatible inputs.|
|4|`if 1 <= value <= 10:`|Apply both bounds.|
|5|`return value`|Keep a valid value.|
|6|`return None`|Reject an out-of-range integer.|
|7|`print([parse_pages(x) for x in [True, "3", 3, 11]])`|Run four distinct cases.|

**Output**

```text
[None, None, 3, None]
```

<details><summary>Main-thread line events</summary>

`1 → 7 → 2 → 3 → 7 → 2 → 3 → 7 → 2 → 4 → 5 → 7 → 2 → 4 → 6 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `object`　Root base class for Python objects. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

bool is a subclass of int. The exact type test deliberately excludes it before checking the inclusive range. Different policies may accept subclasses.

## What changes in this version?

What slips through an isinstance check?　[Exercise](../exercises/063.py)

```python
def parse_pages(value: object) -> int | None:
    if not isinstance(value, int):
        return None
    if 1 <= value <= 10:
        return value
    return None
print([parse_pages(x) for x in [True, "3", 3, 11]])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-    if type(value) is not int:
+    if not isinstance(value, int):
```

```text
[True, None, 3, None]
```

True is an instance of int and compares like one. The function returns the original Boolean, while text and eleven still fail.

`1 → 7 → 2 → 4 → 5 → 7 → 2 → 3 → 7 → 2 → 4 → 5 → 7 → 2 → 4 → 6 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`def parse_pages(value: object) -> int \| None:`|Accept an unknown value.|
|2|`if not isinstance(value, int):`|True is an instance of int and compares like one. The function returns the original Boolean, while text and eleven still fail.|
|3|`return None`|Reject incompatible inputs.|
|4|`if 1 <= value <= 10:`|Apply both bounds.|
|5|`return value`|Keep a valid value.|
|6|`return None`|Reject an out-of-range integer.|
|7|`print([parse_pages(x) for x in [True, "3", 3, 11]])`|Run four distinct cases.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `object`　Root base class for Python objects. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Part review

Does an int annotation block text?

<details><summary>Suggested approach</summary>

Ordinary functions do not enforce it. Find an actual validator and test a string.

</details>

## Independent review

Pass True as a page number. It satisfies an isinstance check for int.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/063%20%E8%BE%93%E5%85%A5%E7%B1%BB%E5%9E%8B%E4%B8%8E%E8%8C%83%E5%9B%B4%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 062](062%20Where%20do%20dataclass%20methods%20come%20from.md) · [064 →](064%20Which%20name%20does%20import%20introduce.md)

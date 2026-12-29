[简体中文](../../book/014%20None%20%E4%B8%8E%E7%A9%BA%E5%80%BC%E5%88%A4%E6%96%AD.md) · [Contents](../SUMMARY.md) · [← 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · [015 →](015%20Reading%20slices%20with%20two%20boundaries.md)

Part 2 · Values, types and truth · 14 / 158

# 014　Telling None, zero and the empty string apart

Before you start · [013 How a default turns zero retries into three](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

Missing, empty and zero can all be falsy. Decide which one means use the default. None is a special object often used for absence. A user might deliberately provide an empty string or request no retries. Preserve such choices when they have meaning.

## Predict the output

[Source](../examples/014.py) · [Replay guide](../visualizations/README.md)

```python
requested = 0
missing = requested is None
retries = 3 if missing else requested
print(missing, retries)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`requested = 0`|Keep a supplied zero.|
|2|`missing = requested is None`|Test identity with the absence marker.|
|3|`retries = 3 if missing else requested`|Select the default only for that marker.|
|4|`print(missing, retries)`|Check both the decision and its consequence.|

**Output**

```text
False 0
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

None is a singleton. An identity check preserves an explicit zero. A conditional expression evaluates only its chosen arm.

## What changes in this version?

When does the fallback finally apply?　[Exercise](../exercises/014.py)

```python
requested = None
missing = requested is None
retries = 3 if missing else requested
print(missing, retries)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-requested = 0
+requested = None
```

```text
True 3
```

None makes missing true, so the retry count becomes three.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`requested = None`|None makes missing true, so the retry count becomes three.|
|2|`missing = requested is None`|Test identity with the absence marker.|
|3|`retries = 3 if missing else requested`|Select the default only for that marker.|
|4|`print(missing, retries)`|Check both the decision and its consequence.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Part review

Why did a request for zero retries turn into three?

<details><summary>Suggested approach</summary>

Zero is falsy. Test for absence explicitly when zero is a valid setting.

</details>

## Independent review

Pass None, zero and empty text separately. Identify which one the tool treats as unset.

[Workshop](../appendix/studio.md) · 025 Are None, zero and empty text interchangeable?

---

[简体中文](../../book/014%20None%20%E4%B8%8E%E7%A9%BA%E5%80%BC%E5%88%A4%E6%96%AD.md) · [Contents](../SUMMARY.md) · [← 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · [015 →](015%20Reading%20slices%20with%20two%20boundaries.md)

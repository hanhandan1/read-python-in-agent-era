[简体中文](../../book/013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md) · [014 →](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

Part 2 · Values, types and truth · 13 / 158

# 013　How a default turns zero retries into three

Before you start · [012 Will a request at the limit pass?](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

A user explicitly sets zero retries. Watch how a convenient fallback undoes that choice. Python considers zero, None and empty built-in containers false in conditions. An expression can stop as soon as the left operand determines which value to return.

## Predict the output

[Source](../examples/013.py) · [Replay guide](../visualizations/README.md)

```python
requested = 0
retries = requested or 3
label = requested and "set"
print(retries, label, not requested)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`requested = 0`|Start with a legitimate zero.|
|2|`retries = requested or 3`|Zero triggers the fallback.|
|3|`label = requested and "set"`|Zero itself short-circuits the label.|
|4|`print(retries, label, not requested)`|Show the values beside the inverted truth test.|

**Output**

```text
3 0 True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

## Why it works

or returns the first truthy operand or the last operand. and stops at the first falsy operand. Only not necessarily produces a Boolean here.

## What changes in this version?

Which expressions now reach the right operand?　[Exercise](../exercises/013.py)

```python
requested = 2
retries = requested or 3
label = requested and "set"
print(retries, label, not requested)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-requested = 0
+requested = 2
```

```text
2 set False
```

Two survives or, enables the label through and and becomes False under not.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`requested = 2`|Two survives or, enables the label through and and becomes False under not.|
|2|`retries = requested or 3`|Zero triggers the fallback.|
|3|`label = requested and "set"`|Zero itself short-circuits the label.|
|4|`print(retries, label, not requested)`|Show the values beside the inverted truth test.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

</details>

## Independent review

Set retries to zero. Compare an explicit None check with or to detect a silent fallback.

[Workshop](../appendix/studio.md) · 024 How do we keep an explicit zero?

---

[简体中文](../../book/013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md) · [014 →](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

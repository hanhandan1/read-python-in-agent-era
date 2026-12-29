[简体中文](../../book/025%20while%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E9%87%8D%E8%AF%95.md) · [Contents](../SUMMARY.md) · [← 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md) · [026 →](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

Part 4 · Conditions, loops and exceptions · 25 / 158

# 025　Finding the exit from a while loop

Before you start · [022 Which matching rule wins?](022%20Which%20matching%20rule%20wins.md)

A retry loop has three independent reasons to stop. Locate the checks before indexing the outcomes. A while loop checks its condition before each pass, including the first. Identify the initial state, the stopping rules and the update that makes progress possible.

## Predict the output

[Source](../examples/025.py) · [Replay guide](../visualizations/README.md)

```python
outcomes = [False, False, True]
budget = 3
attempts = 0
ok = False
while attempts < budget and attempts < len(outcomes) and not ok:
    ok = outcomes[attempts]
    attempts += 1
print(attempts, ok)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`outcomes = [False, False, True]`|Prepare a reproducible sequence.|
|2|`budget = 3`|Limit work.|
|3|`attempts = 0`|Start before the first attempt.|
|4|`ok = False`|Record no success yet.|
|5|`while attempts < budget and attempts < len(outcomes) and not ok:`|Check budget, available data and success.|
|6|`ok = outcomes[attempts]`|Read at the old index.|
|7|`attempts += 1`|Advance exactly once.|
|8|`print(attempts, ok)`|Report attempts and final status.|

**Output**

```text
3 True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Short-circuit evaluation protects the next read. Increment the attempt count on both success and failure or a failure can repeat forever.

## What changes in this version?

Can the last success still be reached?　[Exercise](../exercises/025.py)

```python
outcomes = [False, False, True]
budget = 2
attempts = 0
ok = False
while attempts < budget and attempts < len(outcomes) and not ok:
    ok = outcomes[attempts]
    attempts += 1
print(attempts, ok)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-budget = 3
+budget = 2
```

```text
2 False
```

The second failure exhausts a budget of two. The third result is never read.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`outcomes = [False, False, True]`|Prepare a reproducible sequence.|
|2|`budget = 2`|The second failure exhausts a budget of two. The third result is never read.|
|3|`attempts = 0`|Start before the first attempt.|
|4|`ok = False`|Record no success yet.|
|5|`while attempts < budget and attempts < len(outcomes) and not ok:`|Check budget, available data and success.|
|6|`ok = outcomes[attempts]`|Use only the first two outcomes before the budget closes the loop.|
|7|`attempts += 1`|Advance exactly once.|
|8|`print(attempts, ok)`|Report attempts and final status.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Assume lookup always fails. Locate the budget decrement on each path, especially early exits.

[Workshop](../appendix/studio.md) · 029 Which iteration ends the loop?

---

[简体中文](../../book/025%20while%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E9%87%8D%E8%AF%95.md) · [Contents](../SUMMARY.md) · [← 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md) · [026 →](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

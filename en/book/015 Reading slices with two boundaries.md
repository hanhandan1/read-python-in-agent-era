[简体中文](../../book/015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md) · [Contents](../SUMMARY.md) · [← 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md) · [016 →](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

Part 3 · Containers and shared references · 15 / 158

# 015　Reading slices with two boundaries

Before you start · [010 How many lines are in the log?](010%20How%20many%20lines%20are%20in%20the%20log.md)

> Identify the container. Does the code take one item, copy the outer layer or change the original object?

```mermaid
flowchart LR
    N0["Collection"] --> N1["Key or index"] --> N2["Object"] --> N3["Change in place"] --> N4["Check other references"]
```

Read the date field from a ticket without including its separators. Number the first position zero. The first character lies at offset zero. A negative index counts back from the end. In a slice, the two colons separate start, stop and optional step.

## Predict the output

[Source](../examples/015.py) · [Replay guide](../visualizations/README.md)

```python
ticket = "QA-0528-17"
print(ticket[0], ticket[-1])
print(ticket[3:7], ticket[-2:])
print(ticket[3:7:2])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`ticket = "QA-0528-17"`|Keep the full ticket.|
|2|`print(ticket[0], ticket[-1])`|Select the first and last characters.|
|3|`print(ticket[3:7], ticket[-2:])`|Read positions three through six and the final pair.|
|4|`print(ticket[3:7:2])`|Take positions three and five.|

**Output**

```text
Q 7
0528 17
02
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)

## Why it works

An index selects one character. A slice starts at the first boundary and stops before the second. A step changes which positions are visited.

## What changes in this version?

What extra character slips into the date?　[Exercise](../exercises/015.py)

```python
ticket = "QA-0528-17"
print(ticket[0], ticket[-1])
print(ticket[3:8], ticket[-2:])
print(ticket[3:7:2])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-print(ticket[3:7], ticket[-2:])
+print(ticket[3:8], ticket[-2:])
```

```text
Q 7
0528- 17
02
```

Index seven holds a hyphen. Moving the stop to eight includes it without affecting the other slices.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`ticket = "QA-0528-17"`|Keep the full ticket.|
|2|`print(ticket[0], ticket[-1])`|Select the first and last characters.|
|3|`print(ticket[3:8], ticket[-2:])`|Index seven holds a hyphen. Moving the stop to eight includes it without affecting the other slices.|
|4|`print(ticket[3:7:2])`|Take positions three and five.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)

</details>

## Independent review

Append a check digit to the ticket. Would a wider slice accidentally include it in the ID?

[Workshop](../appendix/studio.md) · 034 Does the slice include the end?

---

[简体中文](../../book/015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md) · [Contents](../SUMMARY.md) · [← 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md) · [016 →](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

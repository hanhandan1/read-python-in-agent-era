[简体中文](../../book/093%20%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AA%97%E5%8F%A3%E4%B8%8E%E9%A2%84%E7%AE%97.md) · [Contents](../SUMMARY.md) · [← 092](092%20How%20many%20tokens%20are%20in%20a%20sentence.md) · [094 →](094%20Inspecting%20the%20prompt%20before%20sending%20it.md)

Part 14 · What the model sees · 93 / 158

# 093　Dividing up the context window

Before you start · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [092 How many tokens are in a sentence?](092%20How%20many%20tokens%20are%20in%20a%20sentence.md)

A model has a fixed window. Reserve instructions and response space before admitting history. Instructions, conversation history, retrieved documents and tool returns compete for a finite window. Leave room for the answer before filling it with past messages.

## Predict the output

[Source](../examples/093.py) · [Replay guide](../visualizations/README.md)

```python
budget = 20 - 6 - 4
history = [("follow-up", 3), ("example", 6), ("original request", 5)]
keep = []
for label, cost in history:
    if cost > budget:
        break
    keep.append(label)
    budget -= cost
print(keep, budget)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`budget = 20 - 6 - 4`|Subtract fixed reservations.|
|2|`history = [("follow-up", 3), ("example", 6), ("original request", 5)]`|Pair messages with estimated costs.|
|3|`keep = []`|Start an empty selection.|
|4|`for label, cost in history:`|Consider each entry.|
|5|`if cost > budget:`|Check available space.|
|6|`break`|Stop at the first overflow.|
|7|`keep.append(label)`|Retain the label.|
|8|`budget -= cost`|Deduct its cost.|
|9|`print(keep, budget)`|Report retained context and space.|

**Output**

```text
['follow-up', 'example'] 1
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 7 → 8 → 4 → 5 → 7 → 8 → 4 → 5 → 6 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

This greedy policy considers recent entries first and stops at the first one that will not fit. An older requirement can disappear even if some budget remains.

## What changes in this version?

Why are five units left unused?　[Exercise](../exercises/093.py)

```python
budget = 20 - 6 - 6
history = [("follow-up", 3), ("example", 6), ("original request", 5)]
keep = []
for label, cost in history:
    if cost > budget:
        break
    keep.append(label)
    budget -= cost
print(keep, budget)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-budget = 20 - 6 - 4
+budget = 20 - 6 - 6
```

```text
['follow-up'] 5
```

The six-unit example no longer fits after the follow-up. break prevents checking the five-unit request behind it.

`1 → 2 → 3 → 4 → 5 → 7 → 8 → 4 → 5 → 6 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`budget = 20 - 6 - 6`|The six-unit example no longer fits after the follow-up. break prevents checking the five-unit request behind it.|
|2|`history = [("follow-up", 3), ("example", 6), ("original request", 5)]`|Pair messages with estimated costs.|
|3|`keep = []`|Start an empty selection.|
|4|`for label, cost in history:`|Consider each entry.|
|5|`if cost > budget:`|Check available space.|
|6|`break`|Stop at the first overflow.|
|7|`keep.append(label)`|Retain the label.|
|8|`budget -= cost`|Deduct its cost.|
|9|`print(keep, budget)`|Report retained context and space.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Reserve output space first. A fitting prompt may leave no room to answer.

[Workshop](../appendix/studio.md) · 089 How much context fits?

---

[简体中文](../../book/093%20%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AA%97%E5%8F%A3%E4%B8%8E%E9%A2%84%E7%AE%97.md) · [Contents](../SUMMARY.md) · [← 092](092%20How%20many%20tokens%20are%20in%20a%20sentence.md) · [094 →](094%20Inspecting%20the%20prompt%20before%20sending%20it.md)

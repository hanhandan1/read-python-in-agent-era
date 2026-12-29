[简体中文](../../book/111%20%E9%87%8D%E8%AF%95%E4%B8%8E%E8%B4%B9%E7%94%A8%E9%A2%84%E7%AE%97.md) · [Contents](../SUMMARY.md) · [← 110](110%20What%20agents%20pass%20to%20one%20another.md) · [112 →](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md)

Part 16 · Retrieval, memory and workflows · 111 / 158

# 111　Retries, budgets and duplicate charges

Before you start · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [105 Memory, planning and stopping conditions](105%20Memory%20planning%20and%20stopping%20conditions.md)

A timeout leaves the client uncertain about completion. Is another attempt affordable? A retry should be bounded by attempts, time and cost. Whether a request can safely be repeated depends on its effects at the destination.

## Predict the output

[Source](../examples/111.py) · [Replay guide](../visualizations/README.md)

```python
balance = 5
cost = 3
outcomes = ["timeout", "success"]
for result in outcomes:
    if balance < cost:
        print("insufficient budget")
        break
    balance -= cost
    print(result, balance)
    if result != "timeout":
        break
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`balance = 5`|Set the available balance.|
|2|`cost = 3`|Price each attempt.|
|3|`outcomes = ["timeout", "success"]`|Provide simulated outcomes.|
|4|`for result in outcomes:`|Consider the next attempt.|
|5|`if balance < cost:`|Check affordability first.|
|6|`print("insufficient budget")`|Explain exhaustion.|
|7|`break`|Stop before incurring cost.|
|8|`balance -= cost`|Charge the attempt.|
|9|`print(result, balance)`|Report the outcome and balance.|
|10|`if result != "timeout":`|Detect a terminal result.|
|11|`break`|Avoid unnecessary retries.|

**Output**

```text
timeout 2
insufficient budget
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 8 → 9 → 10 → 4 → 5 → 6 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

Reserve cost before each call. A timeout can consume budget even when no reply arrives. Use operation IDs to avoid duplicating external effects on retries.

## What changes in this version?

What does one additional unit buy?　[Exercise](../exercises/111.py)

```python
balance = 6
cost = 3
outcomes = ["timeout", "success"]
for result in outcomes:
    if balance < cost:
        print("insufficient budget")
        break
    balance -= cost
    print(result, balance)
    if result != "timeout":
        break
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-balance = 5
+balance = 6
```

```text
timeout 3
success 0
```

Six funds two attempts. After the timeout three remain, exactly enough for the success.

`1 → 2 → 3 → 4 → 5 → 8 → 9 → 10 → 4 → 5 → 8 → 9 → 10 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`balance = 6`|Six funds two attempts. After the timeout three remain, exactly enough for the success.|
|2|`cost = 3`|Price each attempt.|
|3|`outcomes = ["timeout", "success"]`|Provide simulated outcomes.|
|4|`for result in outcomes:`|Consider the next attempt.|
|5|`if balance < cost:`|Check affordability first.|
|6|`print("insufficient budget")`|Explain exhaustion.|
|7|`break`|Stop before incurring cost.|
|8|`balance -= cost`|Charge the attempt.|
|9|`print(result, balance)`|Report the outcome and balance.|
|10|`if result != "timeout":`|Detect a terminal result.|
|11|`break`|Avoid unnecessary retries.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

What if the charge completed before timeout? Replay the same operation ID.

[Workshop](../appendix/studio.md) · 072 Can a retry charge twice?

---

[简体中文](../../book/111%20%E9%87%8D%E8%AF%95%E4%B8%8E%E8%B4%B9%E7%94%A8%E9%A2%84%E7%AE%97.md) · [Contents](../SUMMARY.md) · [← 110](110%20What%20agents%20pass%20to%20one%20another.md) · [112 →](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md)

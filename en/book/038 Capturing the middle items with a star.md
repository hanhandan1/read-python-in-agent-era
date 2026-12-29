[简体中文](../../book/038%20%E6%98%9F%E5%8F%B7%E8%A7%A3%E5%8C%85.md) · [Contents](../SUMMARY.md) · [← 037](037%20Which%20records%20disappear%20in%20a%20dictionary.md) · [039 →](039%20Reading%20and%20in%20tool%20calls.md)

Part 6 · Unpacking compact expressions · 38 / 158

# 038　Capturing the middle items with a star

Before you start · [018 Why does a one-item tuple need a comma?](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

A trace starts with a question and ends with an answer. The middle may contain any number of steps. Unpacking assigns positions to separate names in one statement. Without a starred target, the number of supplied elements must match the receiving positions.

## Predict the output

[Source](../examples/038.py) · [Replay guide](../visualizations/README.md)

```python
trace = ("question", "look up word", "look up page", "answer")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`trace = ("question", "look up word", "look up page", "answer")`|Store an ordered trace.|
|2|`question, *steps, answer = trace`|Reserve the first and last slots.|
|3|`report = [question, *steps, answer]`|Expand the middle into a new list.|
|4|`print(question, steps, answer)`|Inspect the three bindings.|
|5|`print(report)`|View the reconstructed sequence.|

**Output**

```text
question ['look up word', 'look up page'] answer
['question', 'look up word', 'look up page', 'answer']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

A starred assignment gathers surplus elements into a list. A star inside a list display spreads elements back out.

## What changes in this version?

Can a trace have no intermediate steps?　[Exercise](../exercises/038.py)

```python
trace = ("question", "answer")
question, *steps, answer = trace
report = [question, *steps, answer]
print(question, steps, answer)
print(report)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-trace = ("question", "look up word", "look up page", "answer")
+trace = ("question", "answer")
```

```text
question [] answer
['question', 'answer']
```

With two endpoints, steps becomes an empty list. Spreading it adds nothing to the report.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`trace = ("question", "answer")`|With two endpoints, steps becomes an empty list. Spreading it adds nothing to the report.|
|2|`question, *steps, answer = trace`|Reserve the first and last slots.|
|3|`report = [question, *steps, answer]`|Expand the middle into a new list.|
|4|`print(question, steps, answer)`|Inspect the three bindings.|
|5|`print(report)`|View the reconstructed sequence.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

A message with only endpoints yields an empty middle list. Avoid indexing its first tool.

[Workshop](../appendix/studio.md) · 041 What lands in the starred variable?

---

[简体中文](../../book/038%20%E6%98%9F%E5%8F%B7%E8%A7%A3%E5%8C%85.md) · [Contents](../SUMMARY.md) · [← 037](037%20Which%20records%20disappear%20in%20a%20dictionary.md) · [039 →](039%20Reading%20and%20in%20tool%20calls.md)

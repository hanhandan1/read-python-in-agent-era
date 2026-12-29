[简体中文](../../book/017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md) · [Contents](../SUMMARY.md) · [← 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [018 →](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

Part 3 · Containers and shared references · 17 / 158

# 017　When does a list change in place?

Before you start · [003 What happens to the old value when a name changes?](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

A queue changes when a task arrives. Compare what the operation returns with what it changes. Square brackets can hold a list of ordered items. A list can change while its identity remains the same. Another variable pointing at it sees those changes.

## Predict the output

[Source](../examples/017.py) · [Replay guide](../visualizations/README.md)

```python
queue = ["find sources", "write summary"]
added = queue.append("verify")
task = queue.pop(0)
print(added, task, queue)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`queue = ["find sources", "write summary"]`|Create a list in arrival order.|
|2|`added = queue.append("verify")`|Append verification and capture its return value.|
|3|`task = queue.pop(0)`|Remove the item at index zero.|
|4|`print(added, task, queue)`|Inspect both results and the remaining queue.|

**Output**

```text
None find sources ['write summary', 'verify']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `pop`　Remove and return an item by index or mapping key. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

append mutates its list and returns None. pop both removes and returns an element. For large first-in queues consider deque.

## What changes in this version?

Which task does pop without an index take?　[Exercise](../exercises/017.py)

```python
queue = ["find sources", "write summary"]
added = queue.append("verify")
task = queue.pop()
print(added, task, queue)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-task = queue.pop(0)
+task = queue.pop()
```

```text
None verify ['find sources', 'write summary']
```

It takes the newly appended final task, leaving the original pair in place.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`queue = ["find sources", "write summary"]`|Create a list in arrival order.|
|2|`added = queue.append("verify")`|Append verification and capture its return value.|
|3|`task = queue.pop()`|It takes the newly appended final task, leaving the original pair in place.|
|4|`print(added, task, queue)`|Inspect both results and the remaining queue.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `pop`　Remove and return an item by index or mapping key. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Queue A, B and C. Verify whether A or C runs first.

[Workshop](../appendix/studio.md) · 036 Which item is removed first?

---

[简体中文](../../book/017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md) · [Contents](../SUMMARY.md) · [← 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [018 →](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

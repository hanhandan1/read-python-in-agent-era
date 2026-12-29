[简体中文](../../book/085%20%E4%B8%B2%E8%A1%8C%E4%B8%8E%E5%B9%B6%E5%8F%91.md) · [Contents](../SUMMARY.md) · [← 084](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · [086 →](086%20Collecting%20results%20from%20a%20thread%20pool.md)

Part 13 · Concurrency, async and timing · 85 / 158

# 085　Who is waiting for whom?

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md) · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md)

> Draw two timelines. Look for waits that can overlap and identify who writes to shared data.

```mermaid
flowchart LR
    N0["Create tasks"] --> N1["Enter event loop"] --> N2["Wait and yield"] --> N3["Resume"] --> N4["Collect results"]
```

Two independent waits take two and five units. Draw their timelines before choosing concurrency. Concurrency allows work to overlap. Parallel execution additionally requires simultaneous execution capacity. Draw dependency arrows before predicting a speedup.

## Predict the output

[Source](../examples/085.py) · [Replay guide](../visualizations/README.md)

```python
waits = [2, 5]
serial = sum(waits)
overlap = max(waits)
print(serial, overlap)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`waits = [2, 5]`|Describe wait durations.|
|2|`serial = sum(waits)`|Sum sequential costs.|
|3|`overlap = max(waits)`|Find the ideal overlap duration.|
|4|`print(serial, overlap)`|Compare both estimates.|

**Output**

```text
7 5
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Serial durations add. Ideal simultaneous waits finish at the longest duration. This arithmetic model ignores scheduling overhead and assumes no dependency.

## What changes in this version?

How much does a third shorter wait add?　[Exercise](../exercises/085.py)

```python
waits = [2, 5, 3]
serial = sum(waits)
overlap = max(waits)
print(serial, overlap)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-waits = [2, 5]
+waits = [2, 5, 3]
```

```text
10 5
```

Serial time rises to ten. Perfect overlap still takes five because the longest wait is unchanged.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`waits = [2, 5, 3]`|Serial time rises to ten. Perfect overlap still takes five because the longest wait is unchanged.|
|2|`serial = sum(waits)`|Sum sequential costs.|
|3|`overlap = max(waits)`|Find the ideal overlap duration.|
|4|`print(serial, overlap)`|Compare both estimates.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Add a third wait. Separate total work from ideal elapsed time.

[Workshop](../appendix/studio.md) · 067 Which waits can overlap?

---

[简体中文](../../book/085%20%E4%B8%B2%E8%A1%8C%E4%B8%8E%E5%B9%B6%E5%8F%91.md) · [Contents](../SUMMARY.md) · [← 084](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md) · [086 →](086%20Collecting%20results%20from%20a%20thread%20pool.md)

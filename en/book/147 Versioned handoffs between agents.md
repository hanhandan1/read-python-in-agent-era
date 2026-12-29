[简体中文](../../book/147%20%E5%A4%9A%20Agent%20%E4%BA%A4%E6%8E%A5%E4%B8%8E%E7%89%88%E6%9C%AC%E5%86%B2%E7%AA%81.md) · [Contents](../SUMMARY.md) · [← 146](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md) · [148 →](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

Part 23 · Connecting memory and collaborators · 147 / 158

# 147　Versioned handoffs between agents

Before you start · [110 What agents pass to one another](110%20What%20agents%20pass%20to%20one%20another.md) · [143 Memory isolation and expiry](143%20Memory%20isolation%20and%20expiry.md)

A writer submits a revision while the review refers to an older draft. Can two successful tasks be merged?

## Predict the output

[Source](../examples/147.py) · [Replay guide](../visualizations/README.md)

```python
current = 2
review = 1
reports = [("T", current, True), ("T", review, True)]
ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)
print("merge" if ok else "review again")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`current = 2`|Record the active revision.|
|2|`review = 1`|Record the reviewed revision.|
|3|`reports = [("T", current, True), ("T", review, True)]`|Collect both reports.|
|4|`ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)`|Require all three checks for each report.|
|5|`print("merge" if ok else "review again")`|Reject stale decisions.|

**Output**

```text
review again
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)

## Why it works

Hand off a task ID, base revision and verdict. At the join verify identity and revision. Follow the short circuit in all. Matching by ID alone reuses stale reviews. Compare and update atomically in storage.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Which condition changes when the review catches up?　[Exercise](../exercises/147.py)

```python
current = 2
review = 2
reports = [("T", current, True), ("T", review, True)]
ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)
print("merge" if ok else "review again")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-review = 1
+review = 2
```

```text
merge
```

The second revision now matches the active draft. Both approval flags were already true.

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`current = 2`|Record the active revision.|
|2|`review = 2`|The second revision now matches the active draft. Both approval flags were already true.|
|3|`reports = [("T", current, True), ("T", review, True)]`|Collect both reports.|
|4|`ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)`|Require all three checks for each report.|
|5|`print("merge" if ok else "review again")`|Reject stale decisions.|

- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)

</details>

## Independent review

Record reviewed and executed revisions separately to prevent stale approval.

[Workshop](../appendix/studio.md) · 073 Which stale handoff is refused?

---

[简体中文](../../book/147%20%E5%A4%9A%20Agent%20%E4%BA%A4%E6%8E%A5%E4%B8%8E%E7%89%88%E6%9C%AC%E5%86%B2%E7%AA%81.md) · [Contents](../SUMMARY.md) · [← 146](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md) · [148 →](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

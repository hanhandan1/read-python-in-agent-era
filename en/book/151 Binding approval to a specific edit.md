[简体中文](../../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md) · [Contents](../SUMMARY.md) · [← 150](150%20Locating%20edits%20with%20the%20AST.md) · [152 →](152%20Checkpoints%20and%20failure%20recovery.md)

Part 24 · Making automation recoverable · 151 / 158

# 151　Binding approval to a specific edit

Before you start · [119 Following tool permissions to side effects](119%20Following%20tool%20permissions%20to%20side%20effects.md) · [150 Locating edits with the AST](150%20Locating%20edits%20with%20the%20AST.md)

A user approves a fix to demo.py. The file changes after review. Is the old approval still sufficient?

## Predict the output

[Source](../examples/151.py) · [Replay guide](../visualizations/README.md)

```python
grant = ("edit", "demo.py", 3, "P1")
revision = 4
left = 1
for attempt in range(2):
    allowed = left > 0 and grant == ("edit", "demo.py", revision, "P1")
    if allowed:
        left -= 1
    print(attempt, allowed, left)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`grant = ("edit", "demo.py", 3, "P1")`|Capture four reviewed fields.|
|2|`revision = 4`|Specify the current revision.|
|3|`left = 1`|Allow one use.|
|4|`for attempt in range(2):`|Repeat the proposal.|
|5|`allowed = left > 0 and grant == ("edit", "demo.py", revision, "P1")`|Check remaining uses and scope.|
|6|`if allowed:`|Consume on acceptance.|
|7|`left -= 1`|Spend one use.|
|8|`print(attempt, allowed, left)`|Log a reviewable decision.|

**Output**

```text
0 False 1
1 False 1
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 8 → 4 → 5 → 6 → 8 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Single-use grant`　Consume a grant on acceptance. A separate receipt records whether the operation happened. [↗ 151](151%20Binding%20approval%20to%20a%20specific%20edit.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

## Why it works

Bind operation, target, base revision, patch identity and a one-use grant. Trace the comparison rejecting stale work. A bare approval flag loses scope. Real systems need trusted revisions, atomic checks and auditing. This example simulates the decision.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Why does a second attempt fail even when the first passes?　[Exercise](../exercises/151.py)

```python
grant = ("edit", "demo.py", 3, "P1")
revision = 3
left = 1
for attempt in range(2):
    allowed = left > 0 and grant == ("edit", "demo.py", revision, "P1")
    if allowed:
        left -= 1
    print(attempt, allowed, left)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-revision = 4
+revision = 3
```

```text
0 True 0
1 False 0
```

The first accepted attempt consumes the grant. A matching revision alone cannot authorize the second.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 4 → 5 → 6 → 8 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`grant = ("edit", "demo.py", 3, "P1")`|Capture four reviewed fields.|
|2|`revision = 3`|The first accepted attempt consumes the grant. A matching revision alone cannot authorize the second.|
|3|`left = 1`|Allow one use.|
|4|`for attempt in range(2):`|Repeat the proposal.|
|5|`allowed = left > 0 and grant == ("edit", "demo.py", revision, "P1")`|Check remaining uses and scope.|
|6|`if allowed:`|Consume on acceptance.|
|7|`left -= 1`|Spend one use.|
|8|`print(attempt, allowed, left)`|Log a reviewable decision.|

- `Single-use grant`　Consume a grant on acceptance. A separate receipt records whether the operation happened. [↗ 151](151%20Binding%20approval%20to%20a%20specific%20edit.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

</details>

## Independent review

Reuse an approval twice. The first success cannot authorize the second action.

[Workshop](../appendix/studio.md) · 114 Can a prior approval authorize a new patch?

---

[简体中文](../../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md) · [Contents](../SUMMARY.md) · [← 150](150%20Locating%20edits%20with%20the%20AST.md) · [152 →](152%20Checkpoints%20and%20failure%20recovery.md)

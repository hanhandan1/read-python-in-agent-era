[简体中文](../../book/152%20%E6%A3%80%E6%9F%A5%E7%82%B9%E4%B8%8E%E6%95%85%E9%9A%9C%E6%81%A2%E5%A4%8D.md) · [Contents](../SUMMARY.md) · [← 151](151%20Binding%20approval%20to%20a%20specific%20edit.md) · [153 →](153%20Evaluation%20sets%20and%20false%20approvals.md)

Part 24 · Making automation recoverable · 152 / 158

# 152　Checkpoints and failure recovery

Before you start · [137 Unique constraints and duplicate writes](137%20Unique%20constraints%20and%20duplicate%20writes.md) · [151 Binding approval to a specific edit](151%20Binding%20approval%20to%20a%20specific%20edit.md)

The assistant stored a result but stopped before saving progress. Where should a restart resume?

## Predict the output

[Source](../examples/152.py) · [Replay guide](../visualizations/README.md)

```python
steps = ["scan", "test", "report"]
receipts = {"scan"}
checkpoint = 1
ran = []
for key in steps[checkpoint:]:
    if key not in receipts:
        ran.append(key)
        receipts.add(key)
print(ran)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`steps = ["scan", "test", "report"]`|Use a distinct action identifier.|
|2|`receipts = {"scan"}`|Model durable success records.|
|3|`checkpoint = 1`|Resume at the first uncertain position.|
|4|`ran = []`|Record new actions only.|
|5|`for key in steps[checkpoint:]:`|Revisit remaining work in order.|
|6|`if key not in receipts:`|Skip confirmed work.|
|7|`ran.append(key)`|Simulate success.|
|8|`receipts.add(key)`|Remember its receipt.|
|9|`print(ran)`|Inspect newly completed work.|

**Output**

```text
['test', 'report']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 5 → 6 → 7 → 8 → 5 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Checkpoint`　A resume position kept separately from actual completion receipts. [↗ 152](152%20Checkpoints%20and%20failure%20recovery.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

## Why it works

A receipt records completion while a checkpoint says where to resume inspection. Reconcile steps against receipts. Replaying by loop index alone risks duplicate effects. Query uncertain remote outcomes and pause when they cannot be verified.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Will step two run again with a stored receipt?　[Exercise](../exercises/152.py)

```python
steps = ["scan", "test", "report"]
receipts = {"scan", "test"}
checkpoint = 1
ran = []
for key in steps[checkpoint:]:
    if key not in receipts:
        ran.append(key)
        receipts.add(key)
print(ran)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-receipts = {"scan"}
+receipts = {"scan", "test"}
```

```text
['report']
```

The checkpoint still points at step two but the receipt skips it. This replay uses known local state.

`1 → 2 → 3 → 4 → 5 → 6 → 5 → 6 → 7 → 8 → 5 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`steps = ["scan", "test", "report"]`|Use a distinct action identifier.|
|2|`receipts = {"scan", "test"}`|The checkpoint still points at step two but the receipt skips it. This replay uses known local state.|
|3|`checkpoint = 1`|Resume at the first uncertain position.|
|4|`ran = []`|Record new actions only.|
|5|`for key in steps[checkpoint:]:`|Revisit remaining work in order.|
|6|`if key not in receipts:`|Skip confirmed work.|
|7|`ran.append(key)`|Simulate success.|
|8|`receipts.add(key)`|Remember its receipt.|
|9|`print(ran)`|Inspect newly completed work.|

- `Checkpoint`　A resume position kept separately from actual completion receipts. [↗ 152](152%20Checkpoints%20and%20failure%20recovery.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

</details>

## Independent review

Restart after a completed step and inspect receipts to avoid duplicate effects.

[Workshop](../appendix/studio.md) · 074 Where does recovery resume?

---

[简体中文](../../book/152%20%E6%A3%80%E6%9F%A5%E7%82%B9%E4%B8%8E%E6%95%85%E9%9A%9C%E6%81%A2%E5%A4%8D.md) · [Contents](../SUMMARY.md) · [← 151](151%20Binding%20approval%20to%20a%20specific%20edit.md) · [153 →](153%20Evaluation%20sets%20and%20false%20approvals.md)

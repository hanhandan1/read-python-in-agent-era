[简体中文](../../book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md) · [Contents](../SUMMARY.md) · [← 137](137%20Unique%20constraints%20and%20duplicate%20writes.md) · [139 →](139%20Local%20inference%20and%20output%20projection.md)

Part 22 · From vectors to agent decisions · 138 / 158

# 138　Vector shapes and embedding lookup

> Distinguish model scores, external replies and host actions.

```mermaid
flowchart LR
    N0["Embed"] --> N1["Project"] --> N2["Adapt"] --> N3["Decide"] --> N4["Budget"]
```

Before you start · [097 How embedding directions capture similarity](097%20How%20embedding%20directions%20capture%20similarity.md) · [092 How many tokens are in a sentence?](092%20How%20many%20tokens%20are%20in%20a%20sentence.md)

Does ID one outrank zero? Treat the ID as a row address and look up an embedding.

## Predict the output

[Source](../examples/138.py) · [Replay guide](../visualizations/README.md)

```python
table = [[3, 0, 1], [0, 3, 1]]
ids = [0, 1]
rows = [table[i] for i in ids]
columns = zip(*rows, strict=True)
print([sum(c) / len(rows) for c in columns])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`table = [[3, 0, 1], [0, 3, 1]]`|Rows count tokens and columns count features.|
|2|`ids = [0, 1]`|Store IDs in input order.|
|3|`rows = [table[i] for i in ids]`|Select one row per ID.|
|4|`columns = zip(*rows, strict=True)`|Unpack rows and align corresponding columns.|
|5|`print([sum(c) / len(rows) for c in columns])`|Average each column over this nonempty input.|

**Output**

```text
[1.5, 1.5, 1.0]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 4 → 5 → 5 → 5 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `zip(strict=True)`　Require equal lengths when consuming the iterables. Mismatched lengths raise ValueError. [↗ 138](138%20Vector%20shapes%20and%20embedding%20lookup.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

A two-by-three table assigns three features per token. Follow row lookup and average corresponding columns to get a three-dimensional vector. Pooling loses order. Averaging IDs would change the result when labels are renumbered.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Which coordinate stays fixed when the first token repeats?　[Exercise](../exercises/138.py)

```python
table = [[3, 0, 1], [0, 3, 1]]
ids = [0, 1, 0]
rows = [table[i] for i in ids]
columns = zip(*rows, strict=True)
print([sum(c) / len(rows) for c in columns])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-ids = [0, 1]
+ids = [0, 1, 0]
```

```text
[2.0, 1.0, 1.0]
```

Both rows end in one. Repetition shifts only the first two averages.

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 5 → 5 → 5 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`table = [[3, 0, 1], [0, 3, 1]]`|Rows count tokens and columns count features.|
|2|`ids = [0, 1, 0]`|Both rows end in one. Repetition shifts only the first two averages.|
|3|`rows = [table[i] for i in ids]`|Select one row per ID.|
|4|`columns = zip(*rows, strict=True)`|Unpack rows and align corresponding columns.|
|5|`print([sum(c) / len(rows) for c in columns])`|Average each column over this nonempty input.|

- `zip(strict=True)`　Require equal lengths when consuming the iterables. Mismatched lengths raise ValueError. [↗ 138](138%20Vector%20shapes%20and%20embedding%20lookup.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Keep both positions for a repeated token. Lookup is not deduplication.

[Workshop](../appendix/studio.md) · 095 How does an ID select a vector?

---

[简体中文](../../book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md) · [Contents](../SUMMARY.md) · [← 137](137%20Unique%20constraints%20and%20duplicate%20writes.md) · [139 →](139%20Local%20inference%20and%20output%20projection.md)

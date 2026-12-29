[简体中文](../../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md) · [Contents](../SUMMARY.md) · [← 145](145%20Skill%20manifests%20and%20capabilities.md) · [147 →](147%20Versioned%20handoffs%20between%20agents.md)

Part 23 · Connecting memory and collaborators · 146 / 158

# 146　Vector retrieval with an evidence threshold

Before you start · [138 Vector shapes and embedding lookup](138%20Vector%20shapes%20and%20embedding%20lookup.md) · [107 Why ranking can miss the answer](107%20Why%20ranking%20can%20miss%20the%20answer.md)

The assistant asks how to run tests. A vector store can rank even weak matches. When should it abstain?

## Predict the output

[Source](../examples/146.py) · [Replay guide](../visualizations/README.md)

```python
docs = {"tests": (0.8, 0.6), "style": (0.6, 0.8)}
q = (1, 0)
scores = {k: sum(a*b for a, b in zip(q, v, strict=True)) for k, v in docs.items()}
best = max(scores, key=scores.get)
limit = 0.75
print(best, best if scores[best] >= limit else None)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`docs = {"tests": (0.8, 0.6), "style": (0.6, 0.8)}`|Index approved unit vectors only.|
|2|`q = (1, 0)`|Use the same feature space.|
|3|`scores = {k: sum(a*b for a, b in zip(q, v, strict=True)) for k, v in docs.items()}`|Score every candidate by dot product.|
|4|`best = max(scores, key=scores.get)`|Pick the highest score in this nonempty set.|
|5|`limit = 0.75`|Choose an illustrative cutoff.|
|6|`print(best, best if scores[best] >= limit else None)`|Compare ranking with admission.|

**Output**

```text
tests tests
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Retrieval threshold`　Admit a candidate only if its score clears the cutoff. Changing it leaves ranking intact. [↗ 146](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Filter by access first, then take dot products of unit vectors for cosine similarity. Follow max and compare the winning score to a threshold calibrated offline. Rank alone cannot verify evidence. Rebuild and recalibrate after changing embedding models.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Does a higher cutoff change the winner?　[Exercise](../exercises/146.py)

```python
docs = {"tests": (0.8, 0.6), "style": (0.6, 0.8)}
q = (1, 0)
scores = {k: sum(a*b for a, b in zip(q, v, strict=True)) for k, v in docs.items()}
best = max(scores, key=scores.get)
limit = 0.9
print(best, best if scores[best] >= limit else None)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-limit = 0.75
+limit = 0.9
```

```text
tests None
```

Tests still wins at 0.8. The higher cutoff changes only whether its evidence reaches generation.

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`docs = {"tests": (0.8, 0.6), "style": (0.6, 0.8)}`|Index approved unit vectors only.|
|2|`q = (1, 0)`|Use the same feature space.|
|3|`scores = {k: sum(a*b for a, b in zip(q, v, strict=True)) for k, v in docs.items()}`|Score every candidate by dot product.|
|4|`best = max(scores, key=scores.get)`|Pick the highest score in this nonempty set.|
|5|`limit = 0.9`|Tests still wins at 0.8. The higher cutoff changes only whether its evidence reaches generation.|
|6|`print(best, best if scores[best] >= limit else None)`|Compare ranking with admission.|

- `Retrieval threshold`　Admit a candidate only if its score clears the cutoff. Changing it leaves ranking intact. [↗ 146](146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Raise the threshold with ranking fixed. Even the top hit may fail.

[Workshop](../appendix/studio.md) · 109 What if the evidence is too weak?

---

[简体中文](../../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md) · [Contents](../SUMMARY.md) · [← 145](145%20Skill%20manifests%20and%20capabilities.md) · [147 →](147%20Versioned%20handoffs%20between%20agents.md)

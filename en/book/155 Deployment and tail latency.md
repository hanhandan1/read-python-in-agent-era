[简体中文](../../book/155%20%E9%83%A8%E7%BD%B2%E7%9B%91%E6%8E%A7%E4%B8%8E%E5%B0%BE%E9%83%A8%E5%BB%B6%E8%BF%9F.md) · [Contents](../SUMMARY.md) · [← 154](154%20Ordering%20web%20and%20desktop%20events.md) · [156 →](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

Part 25 · From an interface to a tested coding assistant · 155 / 158

# 155　Deployment and tail latency

Before you start · [075 Why is the log message missing?](075%20Why%20is%20the%20log%20message%20missing.md) · [153 Evaluation sets and false approvals](153%20Evaluation%20sets%20and%20false%20approvals.md)

A release feels fast on average but some calls approach timeout. Which metric captures slow requests?

## Predict the output

[Source](../examples/155.py) · [Replay guide](../visualizations/README.md)

```python
from math import ceil
slow = 1
ms = [10] * (20 - slow) + [900] * slow
rank = ceil(0.95 * len(ms))
print(sorted(ms)[rank - 1], max(ms))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from math import ceil`|Import upward rounding.|
|2|`slow = 1`|Set the slow count.|
|3|`ms = [10] * (20 - slow) + [900] * slow`|Keep the total at twenty.|
|4|`rank = ceil(0.95 * len(ms))`|Compute nearest rank.|
|5|`print(sorted(ms)[rank - 1], max(ms))`|Compare p95 and maximum.|

**Output**

```text
10 900
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Nearest rank`　Multiply the quantile by sample count and round upward for a one-based position. [↗ 155](155%20Deployment%20and%20tail%20latency.md)
- `ceil`　Round up to the smallest integer at least as large. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Fix a time window and unit. Nearest-rank p95 selects sorted position ceil(0.95n). Convert to zero-based indexing carefully. Means can hide slow requests. During rollout monitor error rate and volume and retain a rollback version.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Why does one more slow request cause a jump?　[Exercise](../exercises/155.py)

```python
from math import ceil
slow = 2
ms = [10] * (20 - slow) + [900] * slow
rank = ceil(0.95 * len(ms))
print(sorted(ms)[rank - 1], max(ms))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-slow = 1
+slow = 2
```

```text
900 900
```

Rank nineteen of twenty is ten with one slow sample and nine hundred with two. The threshold crosses a discrete rank.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`from math import ceil`|Import upward rounding.|
|2|`slow = 2`|Rank nineteen of twenty is ten with one slow sample and nine hundred with two. The threshold crosses a discrete rank.|
|3|`ms = [10] * (20 - slow) + [900] * slow`|Keep the total at twenty.|
|4|`rank = ceil(0.95 * len(ms))`|Compute nearest rank.|
|5|`print(sorted(ms)[rank - 1], max(ms))`|Compare p95 and maximum.|

- `Nearest rank`　Multiply the quantile by sample count and round upward for a one-based position. [↗ 155](155%20Deployment%20and%20tail%20latency.md)
- `ceil`　Round up to the smallest integer at least as large. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Mark the percentile observation in sorted order before adding another slow request.

[Workshop](../appendix/studio.md) · 087 Which observation determines tail latency?

---

[简体中文](../../book/155%20%E9%83%A8%E7%BD%B2%E7%9B%91%E6%8E%A7%E4%B8%8E%E5%B0%BE%E9%83%A8%E5%BB%B6%E8%BF%9F.md) · [Contents](../SUMMARY.md) · [← 154](154%20Ordering%20web%20and%20desktop%20events.md) · [156 →](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

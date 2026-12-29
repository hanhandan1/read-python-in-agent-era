[简体中文](../../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md) · [Contents](../SUMMARY.md) · [← 138](138%20Vector%20shapes%20and%20embedding%20lookup.md) · [140 →](140%20Model%20SDK%20response%20adapters.md)

Part 22 · From vectors to agent decisions · 139 / 158

# 139　Local inference and output projection

Before you start · [095 How attention combines clues](095%20How%20attention%20combines%20clues.md) · [096 From candidate scores to the next token](096%20From%20candidate%20scores%20to%20the%20next%20token.md)

A model has encoded context into a row of numbers. How do we choose a token? Run a two-candidate forward pass locally.

## Predict the output

[Source](../examples/139.py) · [Replay guide](../visualizations/README.md)

```python
hidden = [2, 1]
weights = {"read": [2, 0], "stop": [0, 1]}
scores = {}
for token, row in weights.items():
    scores[token] = sum(a*b for a, b in zip(hidden, row, strict=True))
print(scores, max(scores, key=scores.get))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`hidden = [2, 1]`|Represent the last position with two features.|
|2|`weights = {"read": [2, 0], "stop": [0, 1]}`|Store a weight row per token.|
|3|`scores = {}`|Prepare a score table.|
|4|`for token, row in weights.items():`|Project each candidate.|
|5|`scores[token] = sum(a*b for a, b in zip(hidden, row, strict=True))`|Require matching dimensions.|
|6|`print(scores, max(scores, key=scores.get))`|Select by score and retain the raw values.|

**Output**

```text
{'read': 4, 'stop': 1} read
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 5 → 4 → 5 → 5 → 5 → 5 → 4 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `max(key=…)`　The key function computes comparison values. The winner is an original input item. [↗ 139](139%20Local%20inference%20and%20output%20projection.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Dot each output row with the hidden vector to obtain a logit. Trace sum into max for greedy decoding. Full inference includes tokenization, embeddings, attention and feed-forward layers. A raw maximum is not a calibrated confidence.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Does swapping hidden components change the vocabulary?　[Exercise](../exercises/139.py)

```python
hidden = [1, 2]
weights = {"read": [2, 0], "stop": [0, 1]}
scores = {}
for token, row in weights.items():
    scores[token] = sum(a*b for a, b in zip(hidden, row, strict=True))
print(scores, max(scores, key=scores.get))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-hidden = [2, 1]
+hidden = [1, 2]
```

```text
{'read': 2, 'stop': 2} read
```

The vocabulary stays fixed. Scores move from four and one to two and two. On a tie max selects the first entry.

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 5 → 4 → 5 → 5 → 5 → 5 → 4 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`hidden = [1, 2]`|The vocabulary stays fixed. Scores move from four and one to two and two. On a tie max selects the first entry.|
|2|`weights = {"read": [2, 0], "stop": [0, 1]}`|Store a weight row per token.|
|3|`scores = {}`|Prepare a score table.|
|4|`for token, row in weights.items():`|Project each candidate.|
|5|`scores[token] = sum(a*b for a, b in zip(hidden, row, strict=True))`|Require matching dimensions.|
|6|`print(scores, max(scores, key=scores.get))`|Select by score and retain the raw values.|

- `max(key=…)`　The key function computes comparison values. The winner is an original input item. [↗ 139](139%20Local%20inference%20and%20output%20projection.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Change the hidden vector. Check the vocabulary independently of output ranking.

[Workshop](../appendix/studio.md) · 096 Which output score is largest?

---

[简体中文](../../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md) · [Contents](../SUMMARY.md) · [← 138](138%20Vector%20shapes%20and%20embedding%20lookup.md) · [140 →](140%20Model%20SDK%20response%20adapters.md)

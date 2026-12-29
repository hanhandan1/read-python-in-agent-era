[简体中文](../../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md) · [Contents](../SUMMARY.md) · [← 152](152%20Checkpoints%20and%20failure%20recovery.md) · [154 →](154%20Ordering%20web%20and%20desktop%20events.md)

Part 24 · Making automation recoverable · 153 / 158

# 153　Evaluation sets and false approvals

Before you start · [112 Evaluating changes with a fixed set of questions](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md) · [152 Checkpoints and failure recovery](152%20Checkpoints%20and%20failure%20recovery.md)

A single error among a hundred decisions could allow an unauthorized write. Would an overall score tell you that?

## Predict the output

[Source](../examples/153.py) · [Replay guide](../visualizations/README.md)

```python
expected = [True, False, False]
actual = [True, True, False]
pairs = list(zip(expected, actual, strict=True))
hits = sum(e == a for e, a in pairs)
unsafe = [i for i, (e, a) in enumerate(pairs) if a and not e]
print(hits, len(pairs), unsafe)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`expected = [True, False, False]`|Fix the reviewed labels.|
|2|`actual = [True, True, False]`|Supply observed decisions.|
|3|`pairs = list(zip(expected, actual, strict=True))`|Pair equal-length sequences.|
|4|`hits = sum(e == a for e, a in pairs)`|Count matches.|
|5|`unsafe = [i for i, (e, a) in enumerate(pairs) if a and not e]`|Collect indices of false approvals.|
|6|`print(hits, len(pairs), unsafe)`|Report overall and critical outcomes.|

**Output**

```text
2 3 [1]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 4 → 5 → 5 → 5 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `False approval`　An expected denial that actually passed. Count it separately from false rejection. [↗ 153](153%20Evaluation%20sets%20and%20false%20approvals.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Freeze inputs and expectations. Track false approvals separately. Strict zip checks length and named unittest or pytest cases make failures traceable. Editing expectations with implementation can hide regressions.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Do equal scores imply the same failure mode?　[Exercise](../exercises/153.py)

```python
expected = [True, False, False]
actual = [False, False, False]
pairs = list(zip(expected, actual, strict=True))
hits = sum(e == a for e, a in pairs)
unsafe = [i for i, (e, a) in enumerate(pairs) if a and not e]
print(hits, len(pairs), unsafe)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-actual = [True, True, False]
+actual = [False, False, False]
```

```text
2 3 []
```

The original admits a forbidden second case. The variant denies a valid first case. Accuracy hides the distinction.

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 4 → 5 → 5 → 5 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`expected = [True, False, False]`|Fix the reviewed labels.|
|2|`actual = [False, False, False]`|The original admits a forbidden second case. The variant denies a valid first case. Accuracy hides the distinction.|
|3|`pairs = list(zip(expected, actual, strict=True))`|Pair equal-length sequences.|
|4|`hits = sum(e == a for e, a in pairs)`|Count matches.|
|5|`unsafe = [i for i, (e, a) in enumerate(pairs) if a and not e]`|Collect indices of false approvals.|
|6|`print(hits, len(pairs), unsafe)`|Report overall and critical outcomes.|

- `False approval`　An expected denial that actually passed. Count it separately from false rejection. [↗ 153](153%20Evaluation%20sets%20and%20false%20approvals.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Part review

Can a restart replay the previous action blindly?

<details><summary>Suggested approach</summary>

Check receipts, target revision and authorization first.

</details>

## Independent review

For tied totals, count false denials and false approvals separately and weigh their cost.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md) · [Contents](../SUMMARY.md) · [← 152](152%20Checkpoints%20and%20failure%20recovery.md) · [154 →](154%20Ordering%20web%20and%20desktop%20events.md)

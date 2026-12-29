[简体中文](../../book/154%20%E5%89%8D%E7%AB%AF%E4%B8%8E%E6%A1%8C%E9%9D%A2%E4%BA%8B%E4%BB%B6%E7%9A%84%E5%85%88%E5%90%8E%E9%A1%BA%E5%BA%8F.md) · [Contents](../SUMMARY.md) · [← 153](153%20Evaluation%20sets%20and%20false%20approvals.md) · [155 →](155%20Deployment%20and%20tail%20latency.md)

Part 25 · From an interface to a tested coding assistant · 154 / 158

# 154　Ordering web and desktop events

> Follow a proposed change through every check that can stop it.

```mermaid
flowchart LR
    N0["Interface"] --> N1["Monitor"] --> N2["Entry"] --> N3["Review"] --> N4["Acceptance"]
```

Before you start · [136 Streaming APIs and message boundaries](136%20Streaming%20APIs%20and%20message%20boundaries.md) · [153 Evaluation sets and false approvals](153%20Evaluation%20sets%20and%20false%20approvals.md)

A user searches twice. The first reply arrives last. Which result belongs on screen?

## Predict the output

[Source](../examples/154.py) · [Replay guide](../visualizations/README.md)

```python
current = 2
events = [(2, "new"), (1, "old")]
view = "loading"
for number, text in events:
    if number == current:
        view = text
print(view)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`current = 2`|Track the latest search.|
|2|`events = [(2, "new"), (1, "old")]`|List events in arrival order.|
|3|`view = "loading"`|Start with a loading view.|
|4|`for number, text in events:`|Model the UI event loop.|
|5|`if number == current:`|Reject obsolete replies.|
|6|`view = text`|Commit visible state.|
|7|`print(view)`|Inspect the final view.|

**Output**

```text
new
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 4 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Request ID`　Give each request a fresh ID and commit only replies matching the active view. [↗ 154](154%20Ordering%20web%20and%20desktop%20events.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

In TypeScript a Reply type can declare numeric id and string text fields. Validate incoming data at runtime. Trace the event handler and commit only the active reply. Arrival order can let stale work overwrite a new view. Keep desktop rendering on the UI thread.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

What appears if older IDs may update the view?　[Exercise](../exercises/154.py)

```python
current = 2
events = [(2, "new"), (1, "old")]
view = "loading"
for number, text in events:
    if number <= current:
        view = text
print(view)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-    if number == current:
+    if number <= current:
```

```text
old
```

The second result appears first and is overwritten by the late first response.

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 6 → 4 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`current = 2`|Track the latest search.|
|2|`events = [(2, "new"), (1, "old")]`|List events in arrival order.|
|3|`view = "loading"`|Start with a loading view.|
|4|`for number, text in events:`|Model the UI event loop.|
|5|`if number <= current:`|The second result appears first and is overwritten by the late first response.|
|6|`view = text`|Commit visible state.|
|7|`print(view)`|Inspect the final view.|

- `Request ID`　Give each request a fresh ID and commit only replies matching the active view. [↗ 154](154%20Ordering%20web%20and%20desktop%20events.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Return an older request last. Only the current request may update the view.

[Workshop](../appendix/studio.md) · 075 Can a stale reply replace a new one?

---

[简体中文](../../book/154%20%E5%89%8D%E7%AB%AF%E4%B8%8E%E6%A1%8C%E9%9D%A2%E4%BA%8B%E4%BB%B6%E7%9A%84%E5%85%88%E5%90%8E%E9%A1%BA%E5%BA%8F.md) · [Contents](../SUMMARY.md) · [← 153](153%20Evaluation%20sets%20and%20false%20approvals.md) · [155 →](155%20Deployment%20and%20tail%20latency.md)

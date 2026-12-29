[简体中文](../../book/142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md) · [Contents](../SUMMARY.md) · [← 141](141%20Writing%20an%20agent%20observation%20loop.md) · [143 →](143%20Memory%20isolation%20and%20expiry.md)

Part 22 · From vectors to agent decisions · 142 / 158

# 142　Choosing prompt context

Before you start · [093 Dividing up the context window](093%20Dividing%20up%20the%20context%20window.md) · [141 Writing an agent observation loop](141%20Writing%20an%20agent%20observation%20loop.md)

Only eight evidence tokens remain. Should the assistant keep an older example or the current error? Identify mandatory instructions first.

## Predict the output

[Source](../examples/142.py) · [Replay guide](../visualizations/README.md)

```python
reserve = 2
room = 14 - reserve - 4
prompt = ["scope"]
for label, cost in [("error", 5), ("example", 3)]:
    if cost <= room:
        prompt.append(label)
        room -= cost
print(prompt, room)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`reserve = 2`|Reserve room for generation.|
|2|`room = 14 - reserve - 4`|Charge four mandatory tokens.|
|3|`prompt = ["scope"]`|Retain scope first.|
|4|`for label, cost in [("error", 5), ("example", 3)]:`|Consider diagnostic value first.|
|5|`if cost <= room:`|Test whether the whole block fits.|
|6|`prompt.append(label)`|Add the selected block.|
|7|`room -= cost`|Subtract its cost.|
|8|`print(prompt, room)`|Check the prompt and spare room.|

**Output**

```text
['scope', 'error', 'example'] 0
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 4 → 5 → 6 → 7 → 4 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)

## Why it works

Reserve output, include mandatory instructions, then fill optional space by priority. Trace the remaining allowance. Costs here are fixtures. Count complete messages with the target tokenizer in practice. Taking only recent messages can drop scope limits.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Which evidence drops out if we reserve one more output token?　[Exercise](../exercises/142.py)

```python
reserve = 3
room = 14 - reserve - 4
prompt = ["scope"]
for label, cost in [("error", 5), ("example", 3)]:
    if cost <= room:
        prompt.append(label)
        room -= cost
print(prompt, room)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-reserve = 2
+reserve = 3
```

```text
['scope', 'error'] 2
```

The allowance falls from eight to seven. The error costs five and the example needs three. Mandatory scope remains.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 4 → 5 → 4 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`reserve = 3`|The allowance falls from eight to seven. The error costs five and the example needs three. Mandatory scope remains.|
|2|`room = 14 - reserve - 4`|Charge four mandatory tokens.|
|3|`prompt = ["scope"]`|Retain scope first.|
|4|`for label, cost in [("error", 5), ("example", 3)]:`|Consider diagnostic value first.|
|5|`if cost <= room:`|Test whether the whole block fits.|
|6|`prompt.append(label)`|Add the selected block.|
|7|`room -= cost`|Subtract its cost.|
|8|`print(prompt, room)`|Check the prompt and spare room.|

- `-=`　Subtract and assign. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)

</details>

## Part review

Is a tool request a final answer?

<details><summary>Suggested approach</summary>

Validate, execute and return evidence, then check limits and stop conditions.

</details>

## Independent review

Reserve more output space and identify which evidence is displaced and why.

[Workshop](../appendix/studio.md) · 097 What is retained when space runs out?

---

[简体中文](../../book/142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md) · [Contents](../SUMMARY.md) · [← 141](141%20Writing%20an%20agent%20observation%20loop.md) · [143 →](143%20Memory%20isolation%20and%20expiry.md)

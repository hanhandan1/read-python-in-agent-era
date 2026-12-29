[简体中文](../../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · [Contents](../SUMMARY.md) · [← 139](139%20Local%20inference%20and%20output%20projection.md) · [141 →](141%20Writing%20an%20agent%20observation%20loop.md)

Part 22 · From vectors to agent decisions · 140 / 158

# 140　Model SDK response adapters

Before you start · [100 Where does a model call begin and end?](100%20Where%20does%20a%20model%20call%20begin%20and%20end.md) · [135 Adapters and dependency injection](135%20Adapters%20and%20dependency%20injection.md)

OpenAI and Anthropic clients expose different response shapes. What should a text-only assistant do with a tool request?

## Predict the output

[Source](../examples/140.py) · [Replay guide](../visualizations/README.md)

```python
from types import SimpleNamespace
tool = SimpleNamespace(type="tool_use")
text = SimpleNamespace(type="text", text="ready")
reply = SimpleNamespace(content=[tool, text])
parts = [b.text for b in reply.content if b.type == "text"]
print("".join(parts) or "needs_action")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from types import SimpleNamespace`|Build a local attribute-based fixture.|
|2|`tool = SimpleNamespace(type="tool_use")`|Represent a block without a text attribute.|
|3|`text = SimpleNamespace(type="text", text="ready")`|Supply a text block.|
|4|`reply = SimpleNamespace(content=[tool, text])`|Preserve block order.|
|5|`parts = [b.text for b in reply.content if b.type == "text"]`|Filter by type before reading text.|
|6|`print("".join(parts) or "needs_action")`|Return text or a visible state.|

**Output**

```text
ready
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `SimpleNamespace`　Build a small attribute container from keywords without validating fields. [↗ 140](140%20Model%20SDK%20response%20adapters.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

Use local objects to model content blocks and collect only text in order. An OpenAI Responses adapter can read output_text while an Anthropic Messages adapter should inspect content blocks. Taking the first block blindly can mistake a tool request for an answer.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Is receiving an object enough when there is no text?　[Exercise](../exercises/140.py)

```python
from types import SimpleNamespace
tool = SimpleNamespace(type="tool_use")
text = SimpleNamespace(type="text", text="ready")
reply = SimpleNamespace(content=[tool])
parts = [b.text for b in reply.content if b.type == "text"]
print("".join(parts) or "needs_action")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-reply = SimpleNamespace(content=[tool, text])
+reply = SimpleNamespace(content=[tool])
```

```text
needs_action
```

An empty collection yields needs_action. The host should inspect the stop reason to distinguish a tool request from truncation or refusal.

`1 → 2 → 3 → 4 → 5 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from types import SimpleNamespace`|Build a local attribute-based fixture.|
|2|`tool = SimpleNamespace(type="tool_use")`|Represent a block without a text attribute.|
|3|`text = SimpleNamespace(type="text", text="ready")`|Supply a text block.|
|4|`reply = SimpleNamespace(content=[tool])`|An empty collection yields needs_action. The host should inspect the stop reason to distinguish a tool request from truncation or refusal.|
|5|`parts = [b.text for b in reply.content if b.type == "text"]`|Filter by type before reading text.|
|6|`print("".join(parts) or "needs_action")`|Return text or a visible state.|

- `SimpleNamespace`　Build a small attribute container from keywords without validating fields. [↗ 140](140%20Model%20SDK%20response%20adapters.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

A successful response can lack text. Avoid treating that as task completion.

[Workshop](../appendix/studio.md) · 081 How do two response shapes converge?

---

[简体中文](../../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · [Contents](../SUMMARY.md) · [← 139](139%20Local%20inference%20and%20output%20projection.md) · [141 →](141%20Writing%20an%20agent%20observation%20loop.md)

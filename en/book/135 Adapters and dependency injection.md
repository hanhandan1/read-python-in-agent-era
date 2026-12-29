[简体中文](../../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [Contents](../SUMMARY.md) · [← 134](134%20Environments%20and%20dependency%20constraints.md) · [136 →](136%20Streaming%20APIs%20and%20message%20boundaries.md)

Part 20 · From data structures to replaceable components · 135 / 158

# 135　Adapters and dependency injection

Before you start · [048 Composition with a retriever and an assistant](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [061 Expressing caller requirements with Protocol](061%20Expressing%20caller%20requirements%20with%20Protocol.md)

Why should a provider change affect the citation renderer? Keep provider-specific fields in one place.

## Predict the output

[Source](../examples/135.py) · [Replay guide](../visualizations/README.md)

```python
def ask(fetch):
    return fetch().strip()
def first():
    return {"text": " A "}["text"]
def second():
    return {"message": {"text": " B "}}["message"]["text"]
print(ask(first))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def ask(fetch):`|Inject the retrieval function.|
|2|`return fetch().strip()`|Depend only on a string result.|
|3|`def first():`|Adapt a flat reply.|
|4|`return {"text": " A "}["text"]`|Extract the text field.|
|5|`def second():`|Adapt a second shape.|
|6|`return {"message": {"text": " B "}}["message"]["text"]`|Unwrap to the same type.|
|7|`print(ask(first))`|Pass the function for later use.|

**Output**

```text
A
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 5 → 7 → 2 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `fetch()`　Here fetch is a parameter receiving a callable. The parentheses trigger execution. [↗ 135](135%20Adapters%20and%20dependency%20injection.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

## Why it works

The caller depends on a function returning text. Follow the argument of ask to see where the adapter translates the response. Branching on every provider in the UI spreads changes across callers.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Who unwraps a nested reply?　[Exercise](../exercises/135.py)

```python
def ask(fetch):
    return fetch().strip()
def first():
    return {"text": " A "}["text"]
def second():
    return {"message": {"text": " B "}}["message"]["text"]
print(ask(second))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -7 +7 @@
-print(ask(first))
+print(ask(second))
```

```text
B
```

The second adapter reads message and then text. The caller still just trims whitespace.

`1 → 3 → 5 → 7 → 2 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`def ask(fetch):`|Inject the retrieval function.|
|2|`return fetch().strip()`|Depend only on a string result.|
|3|`def first():`|Adapt a flat reply.|
|4|`return {"text": " A "}["text"]`|Extract the text field.|
|5|`def second():`|Adapt a second shape.|
|6|`return {"message": {"text": " B "}}["message"]["text"]`|Unwrap to the same type.|
|7|`print(ask(second))`|The second adapter reads message and then text. The caller still just trims whitespace.|

- `fetch()`　Here fetch is a parameter receiving a callable. The parentheses trigger execution. [↗ 135](135%20Adapters%20and%20dependency%20injection.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

</details>

## Part review

Does binding prove a tool will work?

<details><summary>Suggested approach</summary>

Check types, versions, permissions and inputs.

</details>

## Independent review

Change the response shape, update only the adapter and assert downstream text.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [Contents](../SUMMARY.md) · [← 134](134%20Environments%20and%20dependency%20constraints.md) · [136 →](136%20Streaming%20APIs%20and%20message%20boundaries.md)

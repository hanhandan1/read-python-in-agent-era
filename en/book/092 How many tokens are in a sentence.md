[简体中文](../../book/092%20%E5%88%86%E8%AF%8D%E4%B8%8E%20Token%20%E7%BC%96%E5%8F%B7.md) · [Contents](../SUMMARY.md) · [← 091](091%20How%20an%20update%20gets%20lost.md) · [093 →](093%20Dividing%20up%20the%20context%20window.md)

Part 14 · What the model sees · 92 / 158

# 092　How many tokens are in a sentence?

Before you start · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md)

> Inspect the actual request. Separate the input and available context from what the model infers.

```mermaid
flowchart LR
    N0["Messages and sources"] --> N1["Tokenize"] --> N2["Build context"] --> N3["Score candidates"] --> N4["Generate tokens"]
```

A tokenizer maps pieces to numeric IDs. Compare the same text split in two different ways. A token is a unit chosen by a tokenizer. Vocabulary entries have IDs. Their numeric ordering does not tell us their lengths or meanings.

## Predict the output

[Source](../examples/092.py) · [Replay guide](../visualizations/README.md)

```python
vocab = {"Read": 7, "Code": 9, "Re": 2, "ad": 3}
pieces = ["Read", "Code"]
ids = [vocab[p] for p in pieces]
text = "".join(pieces)
print(text, len(text), len(ids), ids)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`vocab = {"Read": 7, "Code": 9, "Re": 2, "ad": 3}`|Associate pieces with integers.|
|2|`pieces = ["Read", "Code"]`|Choose a segmentation.|
|3|`ids = [vocab[p] for p in pieces]`|Look up each piece in order.|
|4|`text = "".join(pieces)`|Recover the surface text.|
|5|`print(text, len(text), len(ids), ids)`|Compare characters, token count and IDs.|

**Output**

```text
ReadCode 8 2 [7, 9]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

The vocabulary defines legal pieces. Character count alone cannot predict a model's token cost. This toy example supplies the segmentation manually.

## What changes in this version?

Can the text stay identical while the IDs change?　[Exercise](../exercises/092.py)

```python
vocab = {"Read": 7, "Code": 9, "Re": 2, "ad": 3}
pieces = ["Re", "ad", "Code"]
ids = [vocab[p] for p in pieces]
text = "".join(pieces)
print(text, len(text), len(ids), ids)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-pieces = ["Read", "Code"]
+pieces = ["Re", "ad", "Code"]
```

```text
ReadCode 8 3 [2, 3, 9]
```

Re and ad join back into Read. ReadCode still has eight characters but now needs three IDs.

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`vocab = {"Read": 7, "Code": 9, "Re": 2, "ad": 3}`|Associate pieces with integers.|
|2|`pieces = ["Re", "ad", "Code"]`|Re and ad join back into Read. ReadCode still has eight characters but now needs three IDs.|
|3|`ids = [vocab[p] for p in pieces]`|Look up each piece in order.|
|4|`text = "".join(pieces)`|Join the three token pieces to recover ReadCode.|
|5|`print(text, len(text), len(ids), ids)`|Compare characters, token count and IDs.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Count IDs again after changing the tokenizer before estimating cost.

[Workshop](../appendix/studio.md) · 088 How does segmentation change IDs?

---

[简体中文](../../book/092%20%E5%88%86%E8%AF%8D%E4%B8%8E%20Token%20%E7%BC%96%E5%8F%B7.md) · [Contents](../SUMMARY.md) · [← 091](091%20How%20an%20update%20gets%20lost.md) · [093 →](093%20Dividing%20up%20the%20context%20window.md)

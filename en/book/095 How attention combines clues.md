[简体中文](../../book/095%20%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%9C%BA%E5%88%B6.md) · [Contents](../SUMMARY.md) · [← 094](094%20Inspecting%20the%20prompt%20before%20sending%20it.md) · [096 →](096%20From%20candidate%20scores%20to%20the%20next%20token.md)

Part 14 · What the model sees · 95 / 158

# 095　How attention combines clues

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md) · [036 Expanding a list comprehension into a loop](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)

Attention can combine clues with unequal weights. Start with two scalar values to see the arithmetic. The simplified calculation focuses on how much each value contributes. It starts after the attention weights have already been chosen.

## Predict the output

[Source](../examples/095.py) · [Replay guide](../visualizations/README.md)

```python
weights = [0.75, 0.25]
values = [4, 12]
parts = [w * v for w, v in zip(weights, values, strict=True)]
print(parts, sum(parts))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`weights = [0.75, 0.25]`|Set normalized weights.|
|2|`values = [4, 12]`|Supply aligned values.|
|3|`parts = [w * v for w, v in zip(weights, values, strict=True)]`|Multiply pairs and demand equal lengths.|
|4|`print(parts, sum(parts))`|Inspect individual contributions and their sum.|

**Output**

```text
[3.0, 3.0] 6.0
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `values`　View its values, including duplicates. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Multiply aligned pairs before summing. Real attention computes weights from queries and keys and mixes value vectors. Here the weights are given.

## What changes in this version?

Which value now dominates?　[Exercise](../exercises/095.py)

```python
weights = [0.25, 0.75]
values = [4, 12]
parts = [w * v for w, v in zip(weights, values, strict=True)]
print(parts, sum(parts))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-weights = [0.75, 0.25]
+weights = [0.25, 0.75]
```

```text
[1.0, 9.0] 10.0
```

The larger value receives three quarters of the weight. Its contribution rises to nine and the total becomes ten.

`1 → 2 → 3 → 3 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`weights = [0.25, 0.75]`|The larger value receives three quarters of the weight. Its contribution rises to nine and the total becomes ten.|
|2|`values = [4, 12]`|Supply aligned values.|
|3|`parts = [w * v for w, v in zip(weights, values, strict=True)]`|Multiply pairs and demand equal lengths.|
|4|`print(parts, sum(parts))`|Inspect individual contributions and their sum.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `values`　View its values, including duplicates. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Swap attention weights and identify which source gains influence.

[Workshop](../appendix/studio.md) · 091 Which positions contribute most?

---

[简体中文](../../book/095%20%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%9C%BA%E5%88%B6.md) · [Contents](../SUMMARY.md) · [← 094](094%20Inspecting%20the%20prompt%20before%20sending%20it.md) · [096 →](096%20From%20candidate%20scores%20to%20the%20next%20token.md)

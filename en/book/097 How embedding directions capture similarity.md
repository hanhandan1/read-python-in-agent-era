[简体中文](../../book/097%20%E5%B5%8C%E5%85%A5%E5%90%91%E9%87%8F%E4%B8%8E%E4%BD%99%E5%BC%A6%E7%9B%B8%E4%BC%BC%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 096](096%20From%20candidate%20scores%20to%20the%20next%20token.md) · [098 →](098%20Checking%20structured%20output.md)

Part 14 · What the model sees · 97 / 158

# 097　How embedding directions capture similarity

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md) · [095 How attention combines clues](095%20How%20attention%20combines%20clues.md)

Two embeddings may have different lengths yet point the same way. Compare directions. An embedding represents an item by coordinates in a vector space. Compare vectors from compatible models and preprocessing pipelines.

## Predict the output

[Source](../examples/097.py) · [Replay guide](../visualizations/README.md)

```python
from math import hypot
query = (1, 0)
note = (3, 4)
dot = sum(x * y for x, y in zip(query, note, strict=True))
similarity = dot / (hypot(*query) * hypot(*note))
print(round(similarity, 3))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from math import hypot`|Import the Euclidean norm.|
|2|`query = (1, 0)`|Use a horizontal query.|
|3|`note = (3, 4)`|Choose a diagonal document vector.|
|4|`dot = sum(x * y for x, y in zip(query, note, strict=True))`|Sum coordinate products.|
|5|`similarity = dot / (hypot(*query) * hypot(*note))`|Divide by the product of lengths.|
|6|`print(round(similarity, 3))`|Round the score.|

**Output**

```text
0.6
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `round`　Round to a given precision. Exact halfway cases round to even for built-in numbers. [↗ 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

## Why it works

Cosine similarity divides a dot product by both norms. A zero vector needs a separate policy. High similarity alone cannot establish factual support.

## What changes in this version?

Why does a longer vector score one?　[Exercise](../exercises/097.py)

```python
from math import hypot
query = (1, 0)
note = (7, 0)
dot = sum(x * y for x, y in zip(query, note, strict=True))
similarity = dot / (hypot(*query) * hypot(*note))
print(round(similarity, 3))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-note = (3, 4)
+note = (7, 0)
```

```text
1.0
```

The new vector points exactly along the query. The numerator and denominator are both seven.

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from math import hypot`|Import the Euclidean norm.|
|2|`query = (1, 0)`|Use a horizontal query.|
|3|`note = (7, 0)`|The new vector points exactly along the query. The numerator and denominator are both seven.|
|4|`dot = sum(x * y for x, y in zip(query, note, strict=True))`|Sum coordinate products.|
|5|`similarity = dot / (hypot(*query) * hypot(*note))`|Divide by the product of lengths.|
|6|`print(round(similarity, 3))`|Round the score.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `round`　Round to a given precision. Exact halfway cases round to even for built-in numbers. [↗ 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

</details>

## Independent review

Scale a vector without rotating it. Compare dot product with cosine similarity.

[Workshop](../appendix/studio.md) · 093 How do direction and length differ?

---

[简体中文](../../book/097%20%E5%B5%8C%E5%85%A5%E5%90%91%E9%87%8F%E4%B8%8E%E4%BD%99%E5%BC%A6%E7%9B%B8%E4%BC%BC%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 096](096%20From%20candidate%20scores%20to%20the%20next%20token.md) · [098 →](098%20Checking%20structured%20output.md)

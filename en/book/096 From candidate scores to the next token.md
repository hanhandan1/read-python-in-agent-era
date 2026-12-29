[简体中文](../../book/096%20%E6%B8%A9%E5%BA%A6%E4%B8%8E%E7%94%9F%E6%88%90%E6%A6%82%E7%8E%87.md) · [Contents](../SUMMARY.md) · [← 095](095%20How%20attention%20combines%20clues.md) · [097 →](097%20How%20embedding%20directions%20capture%20similarity.md)

Part 14 · What the model sees · 96 / 158

# 096　From candidate scores to the next token

Before you start · [009 Why does the total cost look slightly off?](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md) · [095 How attention combines clues](095%20How%20attention%20combines%20clues.md)

Two candidates have unequal scores. How does temperature affect their probabilities? Candidate scores become a distribution after scaling and normalization. Sampling from that distribution is another operation with its own source of variability.

## Predict the output

[Source](../examples/096.py) · [Replay guide](../visualizations/README.md)

```python
from math import exp
scores = [3.0, 1.0]
temperature = 1.0
peak = max(scores)
weights = [exp((s - peak) / temperature) for s in scores]
total = sum(weights)
print([round(w / total, 3) for w in weights])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from math import exp`|Load the exponential function.|
|2|`scores = [3.0, 1.0]`|Set candidate scores.|
|3|`temperature = 1.0`|Choose a positive scale.|
|4|`peak = max(scores)`|Find the largest score.|
|5|`weights = [exp((s - peak) / temperature) for s in scores]`|Exponentiate scaled differences.|
|6|`total = sum(weights)`|Compute the normalizer.|
|7|`print([round(w / total, 3) for w in weights])`|Divide and round for display.|

**Output**

```text
[0.881, 0.119]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 6 → 7 → 7 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `exp`　Raise Euler's number to a power. [↗ 096](096%20From%20candidate%20scores%20to%20the%20next%20token.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `round`　Round to a given precision. Exact halfway cases round to even for built-in numbers. [↗ 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

## Why it works

Divide score differences by a positive temperature before exponentiating. Subtracting the maximum keeps the largest exponential at one. Normalization produces probabilities, not a sampled answer.

## What changes in this version?

Can the runner-up gain probability without overtaking the leader?　[Exercise](../exercises/096.py)

```python
from math import exp
scores = [3.0, 1.0]
temperature = 2.0
peak = max(scores)
weights = [exp((s - peak) / temperature) for s in scores]
total = sum(weights)
print([round(w / total, 3) for w in weights])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-temperature = 1.0
+temperature = 2.0
```

```text
[0.731, 0.269]
```

Doubling the temperature reduces the effective gap. The second share rises from about 0.119 to 0.269.

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 6 → 7 → 7 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`from math import exp`|Load the exponential function.|
|2|`scores = [3.0, 1.0]`|Set candidate scores.|
|3|`temperature = 2.0`|Doubling the temperature reduces the effective gap. The second share rises from about 0.119 to 0.269.|
|4|`peak = max(scores)`|Find the largest score.|
|5|`weights = [exp((s - peak) / temperature) for s in scores]`|Exponentiate scaled differences.|
|6|`total = sum(weights)`|Compute the normalizer.|
|7|`print([round(w / total, 3) for w in weights])`|Divide and round for display.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `exp`　Raise Euler's number to a power. [↗ 096](096%20From%20candidate%20scores%20to%20the%20next%20token.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `max`　Choose the largest item. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `round`　Round to a given precision. Exact halfway cases round to even for built-in numbers. [↗ 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

</details>

## Independent review

Vary only temperature. Compare probability changes with the ranking of the largest score.

[Workshop](../appendix/studio.md) · 092 How does temperature change sampling?

---

[简体中文](../../book/096%20%E6%B8%A9%E5%BA%A6%E4%B8%8E%E7%94%9F%E6%88%90%E6%A6%82%E7%8E%87.md) · [Contents](../SUMMARY.md) · [← 095](095%20How%20attention%20combines%20clues.md) · [097 →](097%20How%20embedding%20directions%20capture%20similarity.md)

[简体中文](../../book/112%20%E6%A3%80%E7%B4%A2%E8%AF%84%E6%B5%8B%E4%B8%8E%E5%91%BD%E4%B8%AD%E7%8E%87.md) · [Contents](../SUMMARY.md) · [← 111](111%20Retries%20budgets%20and%20duplicate%20charges.md) · [113 →](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

Part 16 · Retrieval, memory and workflows · 112 / 158

# 112　Evaluating changes with a fixed set of questions

Before you start · [036 Expanding a list comprehension into a loop](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md) · [107 Why ranking can miss the answer](107%20Why%20ranking%20can%20miss%20the%20answer.md)

A ranking change looks promising on one question. Keep a fixed set to measure the effect. Choose the evaluation questions and expected sources before running either version. Keep the denominator and the retrieval depth visible.

## Predict the output

[Source](../examples/112.py) · [Replay guide](../visualizations/README.md)

```python
cases = [("B", ["A", "B"]), ("C", ["C", "D"]), ("E", ["A", "D"])]
k = 1
hits = [target in ranking[:k] for target, ranking in cases]
passed = sum(hits)
print(hits, f"{passed}/{len(cases)}")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [("B", ["A", "B"]), ("C", ["C", "D"]), ("E", ["A", "D"])]`|Pair targets with rankings.|
|2|`k = 1`|Choose the evaluation depth.|
|3|`hits = [target in ranking[:k] for target, ranking in cases]`|Test membership in each prefix.|
|4|`passed = sum(hits)`|Count successful cases.|
|5|`print(hits, f"{passed}/{len(cases)}")`|Expose individual failures and the aggregate.|

**Output**

```text
[False, True, False] 1/3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

For each question ask whether its target appears in the first K results. Summing Boolean flags counts successful questions. This measures retrieval hits, not answer quality.

## What changes in this version?

Which question benefits from a deeper cutoff?　[Exercise](../exercises/112.py)

```python
cases = [("B", ["A", "B"]), ("C", ["C", "D"]), ("E", ["A", "D"])]
k = 2
hits = [target in ranking[:k] for target, ranking in cases]
passed = sum(hits)
print(hits, f"{passed}/{len(cases)}")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-k = 1
+k = 2
```

```text
[True, True, False] 2/3
```

B becomes visible at rank two. C already passed and E is still missing, so hits rise from one to two out of three.

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [("B", ["A", "B"]), ("C", ["C", "D"]), ("E", ["A", "D"])]`|Pair targets with rankings.|
|2|`k = 2`|B becomes visible at rank two. C already passed and E is still missing, so hits rise from one to two out of three.|
|3|`hits = [target in ranking[:k] for target, ranking in cases]`|Test membership in each prefix.|
|4|`passed = sum(hits)`|Count successful cases.|
|5|`print(hits, f"{passed}/{len(cases)}")`|Expose individual failures and the aggregate.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `sum`　Accumulate a numeric iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Part review

Why abstain if a retriever always returns a winner?

<details><summary>Suggested approach</summary>

Even irrelevant candidates have a ranking. Verify match strength, provenance and support.

</details>

## Independent review

Fix the evaluation set and denominator before varying candidate count.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/112%20%E6%A3%80%E7%B4%A2%E8%AF%84%E6%B5%8B%E4%B8%8E%E5%91%BD%E4%B8%AD%E7%8E%87.md) · [Contents](../SUMMARY.md) · [← 111](111%20Retries%20budgets%20and%20duplicate%20charges.md) · [113 →](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

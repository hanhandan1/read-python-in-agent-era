[简体中文](../../book/107%20%E6%A3%80%E7%B4%A2%E6%8E%92%E5%BA%8F%E4%B8%8E%20Top%20K.md) · [Contents](../SUMMARY.md) · [← 106](106%20Chunking%20evidence%20for%20RAG.md) · [108 →](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)

Part 16 · Retrieval, memory and workflows · 107 / 158

# 107　Why ranking can miss the answer

Before you start · [020 Finding duplicates and gaps with sets](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [040 The key function behind a sort](040%20The%20key%20function%20behind%20a%20sort.md)

A retriever rewards shared keywords. Predict the first two candidates before sorting. A ranking function assigns a score to each candidate. A cutoff controls how much evidence is passed downstream. These are two different places to investigate a miss.

## Predict the output

[Source](../examples/107.py) · [Replay guide](../visualizations/README.md)

```python
query = {"weekend", "return"}
docs = {"A": {"weekday", "return"}, "B": {"weekend", "return"}, "C": {"borrow"}}
scores = [(key, len(words & query)) for key, words in docs.items()]
ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)
k = 1
print(ranked[:k])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`query = {"weekend", "return"}`|Specify two query terms.|
|2|`docs = {"A": {"weekday", "return"}, "B": {"weekend", "return"}, "C": {"borrow"}}`|Represent each document as a set.|
|3|`scores = [(key, len(words & query)) for key, words in docs.items()]`|Count shared words.|
|4|`ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)`|Rank by descending score.|
|5|`k = 1`|Choose the cutoff.|
|6|`print(ranked[:k])`|Show only the selected prefix.|

**Output**

```text
[('B', 2)]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 4 → 4 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `&`　Intersect sets or perform bitwise AND. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Intersection size is a simple lexical score. Top K limits how many candidates reach later stages. Neither ranking nor a large K guarantees relevance.

## What changes in this version?

Why does A enter without any score changing?　[Exercise](../exercises/107.py)

```python
query = {"weekend", "return"}
docs = {"A": {"weekday", "return"}, "B": {"weekend", "return"}, "C": {"borrow"}}
scores = [(key, len(words & query)) for key, words in docs.items()]
ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)
k = 2
print(ranked[:k])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-k = 1
+k = 2
```

```text
[('B', 2), ('A', 1)]
```

The cutoff now admits the runner-up with one matching term. B still leads with two.

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 4 → 4 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`query = {"weekend", "return"}`|Specify two query terms.|
|2|`docs = {"A": {"weekday", "return"}, "B": {"weekend", "return"}, "C": {"borrow"}}`|Represent each document as a set.|
|3|`scores = [(key, len(words & query)) for key, words in docs.items()]`|Count shared words.|
|4|`ranked = sorted(scores, key=lambda pair: pair[1], reverse=True)`|Rank by descending score.|
|5|`k = 2`|The cutoff now admits the runner-up with one matching term. B still leads with two.|
|6|`print(ranked[:k])`|Show only the selected prefix.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `&`　Intersect sets or perform bitwise AND. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Raise the candidate count from one to two. Distinguish retrieval hits from answer quality.

[Workshop](../appendix/studio.md) · 103 Does first place guarantee relevance?

---

[简体中文](../../book/107%20%E6%A3%80%E7%B4%A2%E6%8E%92%E5%BA%8F%E4%B8%8E%20Top%20K.md) · [Contents](../SUMMARY.md) · [← 106](106%20Chunking%20evidence%20for%20RAG.md) · [108 →](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)

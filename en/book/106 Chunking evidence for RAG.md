[简体中文](../../book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md) · [Contents](../SUMMARY.md) · [← 105](105%20Memory%20planning%20and%20stopping%20conditions.md) · [107 →](107%20Why%20ranking%20can%20miss%20the%20answer.md)

Part 16 · Retrieval, memory and workflows · 106 / 158

# 106　Chunking evidence for RAG

Before you start · [015 Reading slices with two boundaries](015%20Reading%20slices%20with%20two%20boundaries.md) · [093 Dividing up the context window](093%20Dividing%20up%20the%20context%20window.md)

> Can you follow each citation in an answer back to its source?

```mermaid
flowchart LR
    N0["Chunk documents"] --> N1["Index"] --> N2["Retrieve"] --> N3["Assemble evidence"] --> N4["Check citations"]
```

A rule spans adjacent sentences. Can one retrieved chunk contain both halves? Retrieval-augmented generation starts by making source material searchable. Splitting into pieces changes which facts can later be retrieved together.

## Predict the output

[Source](../examples/106.py) · [Replay guide](../visualizations/README.md)

```python
sentences = ["Use the east entrance", "Open as usual on weekends", "self-service returns", "staff service unavailable"]
width = 2
stride = 1
for start in range(0, len(sentences), stride):
    chunk = sentences[start:start + width]
    print(start, ". ".join(chunk))
    if start + width >= len(sentences):
        break
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`sentences = ["Use the east entrance", "Open as usual on weekends", "self-service returns", "staff service unavailable"]`|Preserve sentence order.|
|2|`width = 2`|Take two at a time.|
|3|`stride = 1`|Advance one position.|
|4|`for start in range(0, len(sentences), stride):`|Generate start positions.|
|5|`chunk = sentences[start:start + width]`|Slice a window.|
|6|`print(start, ". ".join(chunk))`|Show its origin and content.|
|7|`if start + width >= len(sentences):`|Check for the final sentence.|
|8|`break`|Avoid a redundant tail.|

**Output**

```text
0 Use the east entrance. Open as usual on weekends
1 Open as usual on weekends. self-service returns
2 self-service returns. staff service unavailable
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 4 → 5 → 6 → 7 → 4 → 5 → 6 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

## Why it works

Width controls the size of a chunk. Stride controls how far its start moves. Overlap keeps some boundary evidence together at the cost of duplicate storage.

## What changes in this version?

Which pair disappears without overlap?　[Exercise](../exercises/106.py)

```python
sentences = ["Use the east entrance", "Open as usual on weekends", "self-service returns", "staff service unavailable"]
width = 2
stride = 2
for start in range(0, len(sentences), stride):
    chunk = sentences[start:start + width]
    print(start, ". ".join(chunk))
    if start + width >= len(sentences):
        break
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-stride = 1
+stride = 2
```

```text
0 Use the east entrance. Open as usual on weekends
2 self-service returns. staff service unavailable
```

The middle window combining weekend opening and self-service returns is lost. Each sentence still occurs somewhere.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 4 → 5 → 6 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`sentences = ["Use the east entrance", "Open as usual on weekends", "self-service returns", "staff service unavailable"]`|Preserve sentence order.|
|2|`width = 2`|Take two at a time.|
|3|`stride = 2`|The middle window combining weekend opening and self-service returns is lost. Each sentence still occurs somewhere.|
|4|`for start in range(0, len(sentences), stride):`|Generate start positions.|
|5|`chunk = sentences[start:start + width]`|Slice a window.|
|6|`print(start, ". ".join(chunk))`|Show its origin and content.|
|7|`if start + width >= len(sentences):`|Check for the final sentence.|
|8|`break`|Avoid a redundant tail.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

</details>

## Independent review

Change the stride and check whether the key phrase survives a chunk boundary.

[Workshop](../appendix/studio.md) · 010 Which evidence reaches the answer?

---

[简体中文](../../book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md) · [Contents](../SUMMARY.md) · [← 105](105%20Memory%20planning%20and%20stopping%20conditions.md) · [107 →](107%20Why%20ranking%20can%20miss%20the%20answer.md)

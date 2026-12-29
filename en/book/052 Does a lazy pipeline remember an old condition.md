[简体中文](../../book/052%20%E7%94%9F%E6%88%90%E5%99%A8%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E6%83%B0%E6%80%A7%E6%B1%82%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 051](051%20Where%20does%20execution%20resume%20after%20yield.md) · [053 →](053%20Where%20does%20a%20decorated%20name%20point.md)

Part 8 · Iteration, wrappers and resources · 52 / 158

# 052　Does a lazy pipeline remember an old condition?

Before you start · [036 Expanding a list comprehension into a loop](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md) · [051 Where does execution resume after yield?](051%20Where%20does%20execution%20resume%20after%20yield.md)

A threshold changes between constructing a pipeline and reading its results. Which value matters? A generator expression uses parentheses and defers most of its computation. A list comprehension uses brackets and builds the selected list immediately.

## Predict the output

[Source](../examples/052.py) · [Replay guide](../visualizations/README.md)

```python
scores = [2, 5, 9]
limit = 4
chosen = (n for n in scores if n >= limit)
limit = 8
print(list(chosen))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`scores = [2, 5, 9]`|Supply three scores.|
|2|`limit = 4`|Choose an initial threshold.|
|3|`chosen = (n for n in scores if n >= limit)`|Describe a deferred filter.|
|4|`limit = 8`|Raise the threshold.|
|5|`print(list(chosen))`|Consume the generator now.|

**Output**

```text
[9]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 3 → 3 → 3 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

The generator expression obtains its outer iterator immediately but tests each score only when consumed. The test looks up the current limit.

## What changes in this version?

What does an eager list capture?　[Exercise](../exercises/052.py)

```python
scores = [2, 5, 9]
limit = 4
chosen = [n for n in scores if n >= limit]
limit = 8
print(list(chosen))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-chosen = (n for n in scores if n >= limit)
+chosen = [n for n in scores if n >= limit]
```

```text
[5, 9]
```

The list tests against four immediately, retaining five and nine. Later reassignment cannot remove either item.

`1 → 2 → 3 → 3 → 3 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`scores = [2, 5, 9]`|Supply three scores.|
|2|`limit = 4`|Choose an initial threshold.|
|3|`chosen = [n for n in scores if n >= limit]`|The list tests against four immediately, retaining five and nine. Later reassignment cannot remove either item.|
|4|`limit = 8`|Raise the threshold.|
|5|`print(list(chosen))`|Consume the generator now.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Change the threshold after constructing the filter. When is it read?

[Workshop](../appendix/studio.md) · 056 Which value does lazy evaluation read?

---

[简体中文](../../book/052%20%E7%94%9F%E6%88%90%E5%99%A8%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E6%83%B0%E6%80%A7%E6%B1%82%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 051](051%20Where%20does%20execution%20resume%20after%20yield.md) · [053 →](053%20Where%20does%20a%20decorated%20name%20point.md)

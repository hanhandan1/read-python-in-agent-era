[简体中文](../../book/081%20%E6%B8%B8%E6%A0%87%E5%88%86%E9%A1%B5%E4%B8%8E%E7%BB%88%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 080](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · [082 →](082%20Mapping%20a%20route%20to%20a%20handler.md)

Part 12 · Network requests and databases · 81 / 158

# 081　Does an empty page end the search?

Before you start · [020 Finding duplicates and gaps with sets](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

A page may contain no records and still provide a cursor. Find the real end signal. A cursor is a token for the next page. Treat it as opaque. The number of results and the existence of a successor are independent facts.

## Predict the output

[Source](../examples/081.py) · [Replay guide](../visualizations/README.md)

```python
pages = {"a": (["A"], "b"), "b": ([], "c"), "c": (["B"], None)}
cursor = "a"
results = []
seen = set()
while cursor is not None:
    if cursor in seen:
        raise ValueError("repeated cursor")
    seen.add(cursor)
    items, cursor = pages[cursor]
    results.extend(items)
print(results)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`pages = {"a": (["A"], "b"), "b": ([], "c"), "c": (["B"], None)}`|Map tokens to batches and successors.|
|2|`cursor = "a"`|Start at the first token.|
|3|`results = []`|Accumulate results.|
|4|`seen = set()`|Track visited tokens.|
|5|`while cursor is not None:`|Continue while a token exists.|
|6|`if cursor in seen:`|Detect a cycle.|
|7|`raise ValueError("repeated cursor")`|Fail explicitly.|
|8|`seen.add(cursor)`|Record this token.|
|9|`items, cursor = pages[cursor]`|Unpack data and advance.|
|10|`results.extend(items)`|Append even if the batch is empty.|
|11|`print(results)`|Inspect the combined results.|

**Output**

```text
['A', 'B']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 10 → 5 → 11`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `extend`　Append each item from an iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The next cursor controls continuation. Tracking visited cursors prevents a broken service from trapping the client in a cycle.

## What changes in this version?

Can the final record still be reached?　[Exercise](../exercises/081.py)

```python
pages = {"a": (["A"], "b"), "b": ([], None), "c": (["B"], None)}
cursor = "a"
results = []
seen = set()
while cursor is not None:
    if cursor in seen:
        raise ValueError("repeated cursor")
    seen.add(cursor)
    items, cursor = pages[cursor]
    results.extend(items)
print(results)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-pages = {"a": (["A"], "b"), "b": ([], "c"), "c": (["B"], None)}
+pages = {"a": (["A"], "b"), "b": ([], None), "c": (["B"], None)}
```

```text
['A']
```

The second page now returns None as its successor. The loop ends before C can supply B.

`1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 10 → 5 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`pages = {"a": (["A"], "b"), "b": ([], None), "c": (["B"], None)}`|The second page now returns None as its successor. The loop ends before C can supply B.|
|2|`cursor = "a"`|Start at the first token.|
|3|`results = []`|Accumulate results.|
|4|`seen = set()`|Track visited tokens.|
|5|`while cursor is not None:`|Continue while a token exists.|
|6|`if cursor in seen:`|Detect a cycle.|
|7|`raise ValueError("repeated cursor")`|Fail explicitly.|
|8|`seen.add(cursor)`|Record this token.|
|9|`items, cursor = pages[cursor]`|Unpack data and advance.|
|10|`results.extend(items)`|Append even if the batch is empty.|
|11|`print(results)`|Inspect the combined results.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `extend`　Append each item from an iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

An empty page may carry another cursor. Consult the pagination contract.

[Workshop](../appendix/studio.md) · 078 Does an empty page end pagination?

---

[简体中文](../../book/081%20%E6%B8%B8%E6%A0%87%E5%88%86%E9%A1%B5%E4%B8%8E%E7%BB%88%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · [Contents](../SUMMARY.md) · [← 080](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · [082 →](082%20Mapping%20a%20route%20to%20a%20handler.md)

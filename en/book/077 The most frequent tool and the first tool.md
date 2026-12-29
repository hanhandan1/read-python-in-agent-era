[简体中文](../../book/077%20Counter%20%E9%A2%91%E6%AC%A1%E7%BB%9F%E8%AE%A1.md) · [Contents](../SUMMARY.md) · [← 076](076%20One%20instant%20two%20calendar%20dates.md) · [078 →](078%20What%20happens%20to%20in%20a%20search%20query.md)

Part 11 · Files, text and the standard library · 77 / 158

# 077　The most frequent tool and the first tool

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [040 The key function behind a sort](040%20The%20key%20function%20behind%20a%20sort.md)

Two tools have the same usage count. Which one leads the report? Counting events answers a different question from counting distinct tool names. Inspect the input order when several names occur equally often.

## Predict the output

[Source](../examples/077.py) · [Replay guide](../visualizations/README.md)

```python
from collections import Counter
events = ["search", "summarize", "search", "summarize", "sort"]
counts = Counter(events)
print(counts.most_common(2))
print(counts["translate"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from collections import Counter`|Load the counting mapping.|
|2|`events = ["search", "summarize", "search", "summarize", "sort"]`|Record ordered events.|
|3|`counts = Counter(events)`|Accumulate frequencies.|
|4|`print(counts.most_common(2))`|Request the top two.|
|5|`print(counts["translate"])`|Look up an unseen event.|

**Output**

```text
[('search', 2), ('summarize', 2)]
0
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Counter`　Count occurrences by key. [↗ 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `most_common`　Return frequent keys and counts in descending order. [↗ 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Counter tracks frequencies and preserves first encounter order for ties. Subscript access to a missing count yields zero without recording an event.

## What changes in this version?

Does get apply the same missing-count rule?　[Exercise](../exercises/077.py)

```python
from collections import Counter
events = ["search", "summarize", "search", "summarize", "sort"]
counts = Counter(events)
print(counts.most_common(2))
print(counts.get("translate"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-print(counts["translate"])
+print(counts.get("translate"))
```

```text
[('search', 2), ('summarize', 2)]
None
```

The inherited dictionary method returns None without an explicit fallback. The ranking is unchanged.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`from collections import Counter`|Load the counting mapping.|
|2|`events = ["search", "summarize", "search", "summarize", "sort"]`|Record ordered events.|
|3|`counts = Counter(events)`|Accumulate frequencies.|
|4|`print(counts.most_common(2))`|Request the top two.|
|5|`print(counts.get("translate"))`|The inherited dictionary method returns None without an explicit fallback. The ranking is unchanged.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Counter`　Count occurrences by key. [↗ 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `most_common`　Return frequent keys and counts in descending order. [↗ 077](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

</details>

## Part review

Why might an existing file fail to parse?

<details><summary>Suggested approach</summary>

Inspect directory, encoding, syntax, top-level type and field types independently.

</details>

## Independent review

Read a missing Counter key via indexing and get. Inspect the resulting types.

[Workshop](../appendix/studio.md) · 043 Which count wins a tie?

---

[简体中文](../../book/077%20Counter%20%E9%A2%91%E6%AC%A1%E7%BB%9F%E8%AE%A1.md) · [Contents](../SUMMARY.md) · [← 076](076%20One%20instant%20two%20calendar%20dates.md) · [078 →](078%20What%20happens%20to%20in%20a%20search%20query.md)

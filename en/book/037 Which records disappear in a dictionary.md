[简体中文](../../book/037%20%E5%AD%97%E5%85%B8%E6%8E%A8%E5%AF%BC%E5%BC%8F%E4%B8%8E%E9%87%8D%E5%A4%8D%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 036](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md) · [038 →](038%20Capturing%20the%20middle%20items%20with%20a%20star.md)

Part 6 · Unpacking compact expressions · 37 / 158

# 037　Which records disappear in a dictionary?

Before you start · [020 Finding duplicates and gaps with sets](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [036 Expanding a list comprehension into a loop](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)

Three rows describe just two tools. Which version survives a repeated key? Braces with a key and value separated by a colon build a dictionary comprehension. Omitting that separator and collecting a single expression builds a set.

## Predict the output

[Source](../examples/037.py) · [Replay guide](../visualizations/README.md)

```python
rows = [("find", 1), ("summarize", 3), ("find", 2)]
versions = {name: version for name, version in rows}
names = {name for name, version in rows}
print(len(rows), len(names), versions["find"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("find", 1), ("summarize", 3), ("find", 2)]`|Keep duplicate names in the input.|
|2|`versions = {name: version for name, version in rows}`|Map each name to its latest encountered value.|
|3|`names = {name for name, version in rows}`|Collect unique names.|
|4|`print(len(rows), len(names), versions["find"])`|Compare counts and inspect find.|

**Output**

```text
3 2 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 2 → 2 → 3 → 3 → 3 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

A dictionary comprehension assigns in iteration order. The last assignment wins regardless of magnitude. A set comprehension keeps distinct names only.

## What changes in this version?

Does a lower version lose to the larger one?　[Exercise](../exercises/037.py)

```python
rows = [("find", 1), ("summarize", 3), ("find", 0)]
versions = {name: version for name, version in rows}
names = {name for name, version in rows}
print(len(rows), len(names), versions["find"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-rows = [("find", 1), ("summarize", 3), ("find", 2)]
+rows = [("find", 1), ("summarize", 3), ("find", 0)]
```

```text
3 2 0
```

The final zero overwrites one. Choosing the newest version would require an explicit comparison.

`1 → 2 → 2 → 2 → 2 → 3 → 3 → 3 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("find", 1), ("summarize", 3), ("find", 0)]`|The final zero overwrites one. Choosing the newest version would require an explicit comparison.|
|2|`versions = {name: version for name, version in rows}`|Map each name to its latest encountered value.|
|3|`names = {name for name, version in rows}`|Collect unique names.|
|4|`print(len(rows), len(names), versions["find"])`|Compare counts and inspect find.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Register the same tool twice. A dictionary retains the last assignment. Decide if overriding is allowed.

[Workshop](../appendix/studio.md) · 040 Which duplicate wins?

---

[简体中文](../../book/037%20%E5%AD%97%E5%85%B8%E6%8E%A8%E5%AF%BC%E5%BC%8F%E4%B8%8E%E9%87%8D%E5%A4%8D%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 036](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md) · [038 →](038%20Capturing%20the%20middle%20items%20with%20a%20star.md)

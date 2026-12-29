[简体中文](../../book/023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md) · [Contents](../SUMMARY.md) · [← 022](022%20Which%20matching%20rule%20wins.md) · [024 →](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

Part 4 · Conditions, loops and exceptions · 23 / 158

# 023　Tracking a growing list of results

Before you start · [017 When does a list change in place?](017%20When%20does%20a%20list%20change%20in%20place.md) · [022 Which matching rule wins?](022%20Which%20matching%20rule%20wins.md)

Clean one tag at a time. An empty tag and a repeated tag are different problems. A for loop takes successive values from an iterable. The indented statements run once for each value. A line aligned with for runs after the loop has finished.

## Predict the output

[Source](../examples/023.py) · [Replay guide](../visualizations/README.md)

```python
raw_tags = [" sources ", " ", "example", "sources"]
tags = []
for raw in raw_tags:
    tag = raw.strip()
    if tag:
        tags.append(tag)
print(tags)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`raw_tags = [" sources ", " ", "example", "sources"]`|Read raw tags.|
|2|`tags = []`|Prepare one destination.|
|3|`for raw in raw_tags:`|Bind the next raw tag.|
|4|`tag = raw.strip()`|Trim both ends.|
|5|`if tag:`|Reject the empty result.|
|6|`tags.append(tag)`|Append accepted values.|
|7|`print(tags)`|Inspect the completed list.|

**Output**

```text
['sources', 'example', 'sources']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 3 → 4 → 5 → 3 → 4 → 5 → 6 → 3 → 4 → 5 → 6 → 3 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The accumulator survives across iterations. Testing a cleaned string skips blanks while retaining repeated nonempty values.

## What changes in this version?

How can we keep only first occurrences?　[Exercise](../exercises/023.py)

```python
raw_tags = [" sources ", " ", "example", "sources"]
tags = []
for raw in raw_tags:
    tag = raw.strip()
    if tag and tag not in tags:
        tags.append(tag)
print(tags)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-    if tag:
+    if tag and tag not in tags:
```

```text
['sources', 'example']
```

The extra membership check rejects the second copy after trimming. Earlier entries keep their order.

`1 → 2 → 3 → 4 → 5 → 6 → 3 → 4 → 5 → 3 → 4 → 5 → 6 → 3 → 4 → 5 → 3 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`raw_tags = [" sources ", " ", "example", "sources"]`|Read raw tags.|
|2|`tags = []`|Prepare one destination.|
|3|`for raw in raw_tags:`|Bind the next raw tag.|
|4|`tag = raw.strip()`|Trim both ends.|
|5|`if tag and tag not in tags:`|The extra membership check rejects the second copy after trimming. Earlier entries keep their order.|
|6|`tags.append(tag)`|Append accepted values.|
|7|`print(tags)`|Inspect the completed list.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Feed empty and duplicate tags. Filtering blanks does not ensure uniqueness or define ordering.

[Workshop](../appendix/studio.md) · 002 Which iteration appends a value?

---

[简体中文](../../book/023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md) · [Contents](../SUMMARY.md) · [← 022](022%20Which%20matching%20rule%20wins.md) · [024 →](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

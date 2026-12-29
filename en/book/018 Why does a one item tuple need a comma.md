[简体中文](../../book/018%20%E5%85%83%E7%BB%84%E4%B8%8E%E5%8D%95%E5%85%83%E7%B4%A0%E5%85%83%E7%BB%84.md) · [Contents](../SUMMARY.md) · [← 017](017%20When%20does%20a%20list%20change%20in%20place.md) · [019 →](019%20Missing%20fields%20in%20dictionaries.md)

Part 3 · Containers and shared references · 18 / 158

# 018　Why does a one-item tuple need a comma?

Before you start · [015 Reading slices with two boundaries](015%20Reading%20slices%20with%20two%20boundaries.md)

A search result contains a title and page. A downstream function expects a collection even for one title. A tuple holds an ordered group of references whose slots cannot be reassigned. A two-item row and a collection containing just its first field have different shapes.

## Predict the output

[Source](../examples/018.py) · [Replay guide](../visualizations/README.md)

```python
hit = ("index", 9)
titles = (hit[0],)
print(titles)
print(len(titles), titles[0])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`hit = ("index", 9)`|Pair title with page.|
|2|`titles = (hit[0],)`|Wrap the first element in a tuple.|
|3|`print(titles)`|Look for the trailing comma.|
|4|`print(len(titles), titles[0])`|Count entries and inspect the first.|

**Output**

```text
('index',)
1 index
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

A comma creates the one-item tuple. Parentheses alone group the expression. Both strings and tuples support indexing, which can hide the mistake.

## What changes in this version?

What will index zero select now?　[Exercise](../exercises/018.py)

```python
hit = ("index", 9)
titles = (hit[0])
print(titles)
print(len(titles), titles[0])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-titles = (hit[0],)
+titles = (hit[0])
```

```text
index
5 i
```

The grouped expression is the string index. Its length is five and its first element is i.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`hit = ("index", 9)`|Pair title with page.|
|2|`titles = (hit[0])`|The grouped expression is the string index. Its length is five and its first element is i.|
|3|`print(titles)`|Inspect the string directly. It no longer has tuple punctuation.|
|4|`print(len(titles), titles[0])`|Count entries and inspect the first.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Pass one tool name to a batch. Does iteration yield the name or individual characters?

[Workshop](../appendix/studio.md) · 037 What makes a one-item tuple?

---

[简体中文](../../book/018%20%E5%85%83%E7%BB%84%E4%B8%8E%E5%8D%95%E5%85%83%E7%B4%A0%E5%85%83%E7%BB%84.md) · [Contents](../SUMMARY.md) · [← 017](017%20When%20does%20a%20list%20change%20in%20place.md) · [019 →](019%20Missing%20fields%20in%20dictionaries.md)

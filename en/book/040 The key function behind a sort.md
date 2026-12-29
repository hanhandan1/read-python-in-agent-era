[简体中文](../../book/040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 039](039%20Reading%20and%20in%20tool%20calls.md) · [041 →](041%20What%20does%20the%20walrus%20operator%20save.md)

Part 6 · Unpacking compact expressions · 40 / 158

# 040　The key function behind a sort

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md) · [018 Why does a one-item tuple need a comma?](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

A ranked list contains two equal scores. How does the sort break the tie? A lambda is a small unnamed function consisting of one expression. Passing it as key lets sorted compare a selected field instead of comparing complete rows.

## Predict the output

[Source](../examples/040.py) · [Replay guide](../visualizations/README.md)

```python
hits = [("A", 8), ("B", 9), ("C", 8)]
ranked = sorted(hits, key=lambda hit: hit[1], reverse=True)
print(ranked)
print(hits)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`hits = [("A", 8), ("B", 9), ("C", 8)]`|Pair names and scores.|
|2|`ranked = sorted(hits, key=lambda hit: hit[1], reverse=True)`|Build a new list ordered by score.|
|3|`print(ranked)`|Inspect the ranking.|
|4|`print(hits)`|Verify the input order.|

**Output**

```text
[('B', 9), ('A', 8), ('C', 8)]
[('A', 8), ('B', 9), ('C', 8)]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 2 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The key function extracts the second tuple field. Python's stable sort preserves input order for equal keys even in descending order.

## What changes in this version?

Does ascending order reverse the tie?　[Exercise](../exercises/040.py)

```python
hits = [("A", 8), ("B", 9), ("C", 8)]
ranked = sorted(hits, key=lambda hit: hit[1], reverse=False)
print(ranked)
print(hits)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-ranked = sorted(hits, key=lambda hit: hit[1], reverse=True)
+ranked = sorted(hits, key=lambda hit: hit[1], reverse=False)
```

```text
[('A', 8), ('C', 8), ('B', 9)]
[('A', 8), ('B', 9), ('C', 8)]
```

A still precedes C. Both now come before B. The original input list never moves.

`1 → 2 → 2 → 2 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`hits = [("A", 8), ("B", 9), ("C", 8)]`|Pair names and scores.|
|2|`ranked = sorted(hits, key=lambda hit: hit[1], reverse=False)`|A still precedes C. Both now come before B. The original input list never moves.|
|3|`print(ranked)`|Inspect the ranking.|
|4|`print(hits)`|Verify the input order.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Add tied hits and check both sort direction and stable tie order.

[Workshop](../appendix/studio.md) · 042 How does the sort key affect order?

---

[简体中文](../../book/040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 039](039%20Reading%20and%20in%20tool%20calls.md) · [041 →](041%20What%20does%20the%20walrus%20operator%20save.md)

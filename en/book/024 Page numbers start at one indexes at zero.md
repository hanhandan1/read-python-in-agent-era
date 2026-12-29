[简体中文](../../book/024%20range%20%E4%B8%8E%20enumerate.md) · [Contents](../SUMMARY.md) · [← 023](023%20Tracking%20a%20growing%20list%20of%20results.md) · [025 →](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

Part 4 · Conditions, loops and exceptions · 24 / 158

# 024　Page numbers start at one, indexes at zero

Before you start · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md)

Readers start counting pages at one. Python starts indexing at zero. An index locates an element, while a page label is what you show a person. A range describes a sequence without first building a list of every integer.

## Predict the output

[Source](../examples/024.py) · [Replay guide](../visualizations/README.md)

```python
pages = ["preface", "contents", "body"]
indices = range(len(pages))
print(list(indices))
for number, title in enumerate(pages, start=1):
    print(number, title)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`pages = ["preface", "contents", "body"]`|List the page titles.|
|2|`indices = range(len(pages))`|Build a zero-based range.|
|3|`print(list(indices))`|Materialize its indices.|
|4|`for number, title in enumerate(pages, start=1):`|Unpack the running number and title.|
|5|`print(number, title)`|Print each pair.|

**Output**

```text
[0, 1, 2]
1 preface
2 contents
3 body
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 4 → 5 → 4 → 5 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)

## Why it works

range stops before its upper limit. enumerate pairs each item with a counter whose starting value you choose.

## What changes in this version?

Does starting at ten skip nine pages?　[Exercise](../exercises/024.py)

```python
pages = ["preface", "contents", "body"]
indices = range(len(pages))
print(list(indices))
for number, title in enumerate(pages, start=10):
    print(number, title)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-for number, title in enumerate(pages, start=1):
+for number, title in enumerate(pages, start=10):
```

```text
[0, 1, 2]
10 preface
11 contents
12 body
```

Only the labels change to ten through twelve. The original indices and page order stay fixed.

`1 → 2 → 3 → 4 → 5 → 4 → 5 → 4 → 5 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`pages = ["preface", "contents", "body"]`|List the page titles.|
|2|`indices = range(len(pages))`|Build a zero-based range.|
|3|`print(list(indices))`|Materialize its indices.|
|4|`for number, title in enumerate(pages, start=10):`|Only the labels change to ten through twelve. The original indices and page order stay fixed.|
|5|`print(number, title)`|Print each pair.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `range`　Represent integers from a start up to an excluded stop. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)

</details>

## Independent review

Start displayed ranks at 10. Check their conversion back to list offsets.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/024%20range%20%E4%B8%8E%20enumerate.md) · [Contents](../SUMMARY.md) · [← 023](023%20Tracking%20a%20growing%20list%20of%20results.md) · [025 →](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

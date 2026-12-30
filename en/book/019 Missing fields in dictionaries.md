[简体中文](../../book/019%20%E5%AD%97%E5%85%B8%E5%8F%96%E5%80%BC%E4%B8%8E%E7%BC%BA%E5%A4%B1%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 018](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md) · [020 →](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

Part 3 · Containers and shared references · 19 / 158

# 019　Missing fields in dictionaries

Before you start · [014 Telling None, zero and the empty string apart](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md) · [015 Reading slices with two boundaries](015%20Reading%20slices%20with%20two%20boundaries.md)

A record can lack a score or carry a score whose value is None. A default behaves differently in the two cases. Tools often return named fields. In a dictionary, braces enclose key-value pairs. A colon separates the lookup key on the left from the stored value on the right. Ask three separate questions. Must the field exist? Is there a sensible fallback? Do we only need to know whether the key is present?

## Predict the output

[Source](../examples/019.py) · [Replay guide](../visualizations/README.md)

```python
record = {"title": "API guide", "score": None}
title = record["title"]
score = record.get("score", 0)
print(title, "score" in record, score)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`record = {"title": "API guide", "score": None}`|Store a title and an explicit empty score.|
|2|`title = record["title"]`|Read a required key.|
|3|`score = record.get("score", 0)`|The score key exists, so get returns its stored None. The fallback 0 is unused.|
|4|`print(title, "score" in record, score)`|Check membership independently of the result.|

**Output**

```text
API guide True None
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

## Why it works

Brackets require the title and raise KeyError if it is absent. get supplies its fallback only for a missing key. Membership lets a reviewer distinguish missing from explicitly empty.

## What changes in this version?

What changes when score is removed?　[Exercise](../exercises/019.py)

```python
record = {"title": "API guide"}
title = record["title"]
score = record.get("score", 0)
print(title, "score" in record, score)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-record = {"title": "API guide", "score": None}
+record = {"title": "API guide"}
```

```text
API guide False 0
```

The membership test becomes False and get returns zero. With the key present, None was the stored value.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`record = {"title": "API guide"}`|The membership test becomes False and get returns zero. With the key present, None was the stored value.|
|2|`title = record["title"]`|Read a required key.|
|3|`score = record.get("score", 0)`|The score key is absent, so get returns the fallback 0.|
|4|`print(title, "score" in record, score)`|Check membership independently of the result.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

</details>

## Independent review

Predict membership and get for a missing key, None and zero. Add 10 to each result. Which input raises TypeError, and why would changing the default to 10 fail to fix it?

[Workshop](../appendix/studio.md) · 038 Missing score or explicit None?

---

[简体中文](../../book/019%20%E5%AD%97%E5%85%B8%E5%8F%96%E5%80%BC%E4%B8%8E%E7%BC%BA%E5%A4%B1%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 018](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md) · [020 →](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

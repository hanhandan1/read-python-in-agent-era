[简体中文](../../book/050%20%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%20next.md) · [Contents](../SUMMARY.md) · [← 049](049%20What%20can%20an%20abstract%20class%20enforce.md) · [051 →](051%20Where%20does%20execution%20resume%20after%20yield.md)

Part 8 · Iteration, wrappers and resources · 50 / 158

# 050　How for uses iter() and next()

Before you start · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md) · [026 Skip one item or stop the search?](026%20Skip%20one%20item%20or%20stop%20the%20search.md)

> Some lines define work that another line triggers later.

```mermaid
flowchart LR
    N0["Define function"] --> N1["Decorate"] --> N2["Call wrapper"] --> N3["Call original"] --> N4["Return result"]
```

Read a for loop as repeated requests to a cursor. The collection and the cursor have different lifetimes. An iterable can supply an iterator. An iterator tracks progress and normally signals exhaustion with StopIteration. The optional second argument to next supplies a fallback.

## Predict the output

[Source](../examples/050.py) · [Replay guide](../visualizations/README.md)

```python
tools = ["query", "summarize"]
cursor = iter(tools)
print(next(cursor))
print(list(cursor))
print(next(cursor, "end"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`tools = ["query", "summarize"]`|Store two tools.|
|2|`cursor = iter(tools)`|Create a cursor.|
|3|`print(next(cursor))`|Take the first tool.|
|4|`print(list(cursor))`|Collect the remainder.|
|5|`print(next(cursor, "end"))`|Use a fallback on exhaustion.|

**Output**

```text
query
['summarize']
end
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `iter`　Obtain an iterator. [↗ 050](050%20How%20for%20uses%20iter%20and%20next.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `next`　Advance an iterator or supply an exhaustion default. [↗ 050](050%20How%20for%20uses%20iter%20and%20next.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

iter obtains an iterator. next advances it. Converting that same iterator to a list consumes what remains. A default handles exhaustion.

## What changes in this version?

Does copying the collection exhaust the cursor?　[Exercise](../exercises/050.py)

```python
tools = ["query", "summarize"]
cursor = iter(tools)
print(next(cursor))
print(list(tools))
print(next(cursor, "end"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-print(list(cursor))
+print(list(tools))
```

```text
query
['query', 'summarize']
summarize
```

No. list uses the original collection independently. The cursor still yields summarize.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`tools = ["query", "summarize"]`|Store two tools.|
|2|`cursor = iter(tools)`|Create a cursor.|
|3|`print(next(cursor))`|Take the first tool.|
|4|`print(list(tools))`|No. list uses the original collection independently. The cursor still yields summarize.|
|5|`print(next(cursor, "end"))`|Use a fallback on exhaustion.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `iter`　Obtain an iterator. [↗ 050](050%20How%20for%20uses%20iter%20and%20next.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `next`　Advance an iterator or supply an exhaustion default. [↗ 050](050%20How%20for%20uses%20iter%20and%20next.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Preview one tool before handing the iterator downstream. Was the first item consumed by the preview?

[Workshop](../appendix/studio.md) · 055 When does iteration end?

---

[简体中文](../../book/050%20%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%20next.md) · [Contents](../SUMMARY.md) · [← 049](049%20What%20can%20an%20abstract%20class%20enforce.md) · [051 →](051%20Where%20does%20execution%20resume%20after%20yield.md)

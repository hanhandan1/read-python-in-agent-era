[简体中文](../../book/082%20%E8%B7%AF%E7%94%B1%E4%B8%8E%E8%AF%B7%E6%B1%82%E5%88%86%E6%B4%BE.md) · [Contents](../SUMMARY.md) · [← 081](081%20Does%20an%20empty%20page%20end%20the%20search.md) · [083 →](083%20Who%20fills%20in%20SQL%20placeholders.md)

Part 12 · Network requests and databases · 82 / 158

# 082　Mapping a route to a handler

Before you start · [048 Composition with a retriever and an assistant](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [080 Is HTTP 200 enough to trust an answer?](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md)

Two requests use the same path with different methods. What distinguishes an unknown operation from an unknown address? A route is an agreement about a method and a path. The handler is a function stored until a matching request arrives.

## Predict the output

[Source](../examples/082.py) · [Replay guide](../visualizations/README.md)

```python
def list_notes():
    return 200, ["preface"]
routes = {("GET", "/notes"): list_notes}
def dispatch(method, path):
    handler = routes.get((method, path))
    if handler is not None:
        return handler()
    if any(p == path for _, p in routes):
        return 405, "method not allowed"
    return 404, "path not found"
print(dispatch("GET", "/notes"))
print(dispatch("POST", "/notes"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def list_notes():`|Define the list handler.|
|2|`return 200, ["preface"]`|Return status and data.|
|3|`routes = {("GET", "/notes"): list_notes}`|Register the function without calling it.|
|4|`def dispatch(method, path):`|Accept the two routing fields.|
|5|`handler = routes.get((method, path))`|Search by pair.|
|6|`if handler is not None:`|Check that a handler exists.|
|7|`return handler()`|Call it and forward the response.|
|8|`if any(p == path for _, p in routes):`|Look for the path under another method.|
|9|`return 405, "method not allowed"`|Report a method mismatch.|
|10|`return 404, "path not found"`|Report a missing route.|
|11|`print(dispatch("GET", "/notes"))`|Test the registered pair.|
|12|`print(dispatch("POST", "/notes"))`|Try an unsupported method.|

**Output**

```text
(200, ['preface'])
(405, 'method not allowed')
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 11 → 5 → 6 → 7 → 2 → 12 → 5 → 6 → 8 → 8 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `any`　Stop at the first truthy item. Empty input gives False. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

A pair of method and path chooses the handler. If no pair matches, checking path existence distinguishes 405 from 404 in this small dispatcher.

## What changes in this version?

Why does the second status change?　[Exercise](../exercises/082.py)

```python
def list_notes():
    return 200, ["preface"]
routes = {("GET", "/notes"): list_notes}
def dispatch(method, path):
    handler = routes.get((method, path))
    if handler is not None:
        return handler()
    if any(p == path for _, p in routes):
        return 405, "method not allowed"
    return 404, "path not found"
print(dispatch("GET", "/notes"))
print(dispatch("POST", "/missing"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -12 +12 @@
-print(dispatch("POST", "/notes"))
+print(dispatch("POST", "/missing"))
```

```text
(200, ['preface'])
(404, 'path not found')
```

No route owns the new path. The dispatcher falls through to 404 instead of recognizing a method mismatch.

`1 → 3 → 4 → 11 → 5 → 6 → 7 → 2 → 12 → 5 → 6 → 8 → 8 → 8 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`def list_notes():`|Define the list handler.|
|2|`return 200, ["preface"]`|Return status and data.|
|3|`routes = {("GET", "/notes"): list_notes}`|Register the function without calling it.|
|4|`def dispatch(method, path):`|Accept the two routing fields.|
|5|`handler = routes.get((method, path))`|Search by pair.|
|6|`if handler is not None:`|Check that a handler exists.|
|7|`return handler()`|Call it and forward the response.|
|8|`if any(p == path for _, p in routes):`|Look for the path under another method.|
|9|`return 405, "method not allowed"`|Report a method mismatch.|
|10|`return 404, "path not found"`|Report a missing route.|
|11|`print(dispatch("GET", "/notes"))`|Test the registered pair.|
|12|`print(dispatch("POST", "/missing"))`|No route owns the new path. The dispatcher falls through to 404 instead of recognizing a method mismatch.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `any`　Stop at the first truthy item. Empty input gives False. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Test absent paths separately from unsupported methods.

[Workshop](../appendix/studio.md) · 079 Which handler serves this path?

---

[简体中文](../../book/082%20%E8%B7%AF%E7%94%B1%E4%B8%8E%E8%AF%B7%E6%B1%82%E5%88%86%E6%B4%BE.md) · [Contents](../SUMMARY.md) · [← 081](081%20Does%20an%20empty%20page%20end%20the%20search.md) · [083 →](083%20Who%20fills%20in%20SQL%20placeholders.md)

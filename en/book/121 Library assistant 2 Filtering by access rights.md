[简体中文](../../book/121%20%E9%A6%86%E8%A7%84%E8%B5%84%E6%96%99%E6%9D%83%E9%99%90%E7%AD%9B%E9%80%89.md) · [Contents](../SUMMARY.md) · [← 120](120%20Library%20assistant%201%20Acceptance%20criteria.md) · [122 →](122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md)

Part 18 · From snippets to a working project · 121 / 158

# 121　Library assistant 2 · Filtering by access rights

Before you start · [063 Validating an unknown page count](063%20Validating%20an%20unknown%20page%20count.md) · [120 Library assistant 1 · Acceptance criteria](120%20Library%20assistant%201%20Acceptance%20criteria.md)

Build the searchable catalog only after deciding which records the reader may see. Filtering visible data at catalog construction time reduces the chance that private material influences search, ranking or citations.

## Predict the output

[Source](../examples/121.py) · [Replay guide](../visualizations/README.md)

```python
rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]
scopes = {"public"}
catalog = {}
seen = set()
for key, scope, text in rows:
    if key in seen or not text.strip():
        raise ValueError("review the data")
    seen.add(key)
    if scope in scopes:
        catalog[key] = text
print(list(catalog))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]`|Keep ID, scope and text together.|
|2|`scopes = {"public"}`|Allow public records.|
|3|`catalog = {}`|Create the filtered catalog.|
|4|`seen = set()`|Track all identifiers.|
|5|`for key, scope, text in rows:`|Unpack each record.|
|6|`if key in seen or not text.strip():`|Reject duplicates or blank text.|
|7|`raise ValueError("review the data")`|Stop on bad source material.|
|8|`seen.add(key)`|Reserve the ID.|
|9|`if scope in scopes:`|Check its audience.|
|10|`catalog[key] = text`|Store only visible content.|
|11|`print(list(catalog))`|Inspect the exposed IDs.|

**Output**

```text
['R1', 'R3']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 5 → 6 → 8 → 9 → 10 → 5 → 11`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

Check identifiers and blank text while loading. Then filter before indexing so private text cannot influence ranking. Obtain scope from trusted authorization state.

## What changes in this version?

Why is R2 now searchable?　[Exercise](../exercises/121.py)

```python
rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]
scopes = {"public", "internal"}
catalog = {}
seen = set()
for key, scope, text in rows:
    if key in seen or not text.strip():
        raise ValueError("review the data")
    seen.add(key)
    if scope in scopes:
        catalog[key] = text
print(list(catalog))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-scopes = {"public"}
+scopes = {"public", "internal"}
```

```text
['R1', 'R2', 'R3']
```

The allowed set explicitly includes internal material. Such an expansion needs a corresponding change in reader authority.

`1 → 2 → 3 → 4 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 10 → 5 → 6 → 8 → 9 → 10 → 5 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]`|Keep ID, scope and text together.|
|2|`scopes = {"public", "internal"}`|The allowed set explicitly includes internal material. Such an expansion needs a corresponding change in reader authority.|
|3|`catalog = {}`|Create the filtered catalog.|
|4|`seen = set()`|Track all identifiers.|
|5|`for key, scope, text in rows:`|Unpack each record.|
|6|`if key in seen or not text.strip():`|Reject duplicates or blank text.|
|7|`raise ValueError("review the data")`|Stop on bad source material.|
|8|`seen.add(key)`|Reserve the ID.|
|9|`if scope in scopes:`|Check its audience.|
|10|`catalog[key] = text`|Store only visible content.|
|11|`print(list(catalog))`|Inspect the exposed IDs.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `set`　A collection of distinct hashable values with no positional indexing. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `raise`　Signal an error or propagate one again. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Filter by visibility before ranking. Add a private record to test isolation.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/121%20%E9%A6%86%E8%A7%84%E8%B5%84%E6%96%99%E6%9D%83%E9%99%90%E7%AD%9B%E9%80%89.md) · [Contents](../SUMMARY.md) · [← 120](120%20Library%20assistant%201%20Acceptance%20criteria.md) · [122 →](122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md)

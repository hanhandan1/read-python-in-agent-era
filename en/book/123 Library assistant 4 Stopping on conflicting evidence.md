[简体中文](../../book/123%20%E9%A6%86%E8%A7%84%E5%86%B2%E7%AA%81%E5%A4%84%E7%90%86.md) · [Contents](../SUMMARY.md) · [← 122](122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md) · [124 →](124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md)

Part 18 · From snippets to a working project · 123 / 158

# 123　Library assistant 4 · Stopping on conflicting evidence

Before you start · [108 Tracing a citation to the original sentence](108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md) · [122 Library assistant 3 · Matching everyday language to rules](122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md)

Two rules mention weekend returns but disagree. Should the assistant pick the first? Two matching sources can disagree even when they share keywords. A safe assistant needs a way to stop rather than guessing which version is current.

## Predict the output

[Source](../examples/123.py) · [Replay guide](../visualizations/README.md)

```python
catalog = {"R1": "weekend self-service returns", "R4": "weekend returns paused"}
terms = ("weekend", "return")
hits = [key for key, text in catalog.items() if all(t in text for t in terms)]
if not hits:
    print("no evidence")
elif len(hits) == 1:
    print("cite", hits[0])
else:
    print("check versions", hits)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R4": "weekend returns paused"}`|Supply conflicting policies.|
|2|`terms = ("weekend", "return")`|Require two terms.|
|3|`hits = [key for key, text in catalog.items() if all(t in text for t in terms)]`|Collect all matching IDs.|
|4|`if not hits:`|Detect absence.|
|5|`print("no evidence")`|Withhold an unsupported claim.|
|6|`elif len(hits) == 1:`|Check for exactly one match.|
|7|`print("cite", hits[0])`|Cite the sole ID.|
|8|`else:`|Handle ambiguity.|
|9|`print("check versions", hits)`|Show candidates for review.|

**Output**

```text
check versions ['R1', 'R4']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 4 → 6 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `elif`　Test another condition after earlier tests failed. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

Keyword overlap cannot distinguish permission from suspension. Separate zero, one and multiple hits. Resolve conflicting versions before quoting a rule.

## What changes in this version?

Why does a borrowing restriction remove the conflict here?　[Exercise](../exercises/123.py)

```python
catalog = {"R1": "weekend self-service returns", "R4": "weekend borrowing paused"}
terms = ("weekend", "return")
hits = [key for key, text in catalog.items() if all(t in text for t in terms)]
if not hits:
    print("no evidence")
elif len(hits) == 1:
    print("cite", hits[0])
else:
    print("check versions", hits)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-catalog = {"R1": "weekend self-service returns", "R4": "weekend returns paused"}
+catalog = {"R1": "weekend self-service returns", "R4": "weekend borrowing paused"}
```

```text
cite R1
```

The second record no longer contains return. Only R1 matches both terms, so the single-hit branch can cite it.

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 3 → 4 → 6 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R4": "weekend borrowing paused"}`|The second record no longer contains return. Only R1 matches both terms, so the single-hit branch can cite it.|
|2|`terms = ("weekend", "return")`|Require two terms.|
|3|`hits = [key for key, text in catalog.items() if all(t in text for t in terms)]`|Collect all matching IDs.|
|4|`if not hits:`|Detect absence.|
|5|`print("no evidence")`|Withhold an unsupported claim.|
|6|`elif len(hits) == 1:`|Check for exactly one match.|
|7|`print("cite", hits[0])`|Cite the sole ID.|
|8|`else:`|Handle ambiguity.|
|9|`print("check versions", hits)`|Show candidates for review.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `elif`　Test another condition after earlier tests failed. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Two rules mention weekends. Do they concern the same action?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/123%20%E9%A6%86%E8%A7%84%E5%86%B2%E7%AA%81%E5%A4%84%E7%90%86.md) · [Contents](../SUMMARY.md) · [← 122](122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md) · [124 →](124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md)

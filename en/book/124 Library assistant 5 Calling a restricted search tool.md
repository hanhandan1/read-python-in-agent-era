[简体中文](../../book/124%20%E6%A3%80%E7%B4%A2%E5%B7%A5%E5%85%B7%E4%B8%8E%E6%9D%83%E9%99%90%E9%99%90%E5%88%B6.md) · [Contents](../SUMMARY.md) · [← 123](123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md) · [125 →](125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md)

Part 18 · From snippets to a working project · 124 / 158

# 124　Library assistant 5 · Calling a restricted search tool

Before you start · [102 Resolving a tool name to a function](102%20Resolving%20a%20tool%20name%20to%20a%20function.md) · [123 Library assistant 4 · Stopping on conflicting evidence](123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md)

Give the assistant a narrow search tool. Inspect both the requested verb and its argument. A small tool surface makes it possible to reason about every supported action. Keep the list of allowed search terms independent of the proposed tool name.

## Predict the output

[Source](../examples/124.py) · [Replay guide](../visualizations/README.md)

```python
catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
def search(term):
    return [key for key, text in catalog.items() if term in text]
tools = {"search": search}
request = {"name": "search", "term": "replacement"}
tool = tools.get(request.get("name"))
term = request.get("term")
if tool is None or term not in ("return", "replacement"):
    print("unsupported")
else:
    print(tool(term))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Use a public catalog.|
|2|`def search(term):`|Declare a search operation.|
|3|`return [key for key, text in catalog.items() if term in text]`|Return IDs containing the term.|
|4|`tools = {"search": search}`|Expose only search.|
|5|`request = {"name": "search", "term": "replacement"}`|Supply a tool proposal.|
|6|`tool = tools.get(request.get("name"))`|Resolve its optional name.|
|7|`term = request.get("term")`|Read the proposed term.|
|8|`if tool is None or term not in ("return", "replacement"):`|Reject unknown tools or unsupported terms.|
|9|`print("unsupported")`|Report the refusal.|
|10|`else:`|Continue with a permitted pair.|
|11|`print(tool(term))`|Call the function and display its result.|

**Output**

```text
['R3']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 4 → 5 → 6 → 7 → 8 → 11 → 3 → 3 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

A registry limits which operations can be selected. A separate term check limits allowed inputs. Validate the rest of the request at the host boundary too.

## What changes in this version?

Can an edit request reuse an allowed term?　[Exercise](../exercises/124.py)

```python
catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
def search(term):
    return [key for key, text in catalog.items() if term in text]
tools = {"search": search}
request = {"name": "edit", "term": "replacement"}
tool = tools.get(request.get("name"))
term = request.get("term")
if tool is None or term not in ("return", "replacement"):
    print("unsupported")
else:
    print(tool(term))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-request = {"name": "search", "term": "replacement"}
+request = {"name": "edit", "term": "replacement"}
```

```text
unsupported
```

The registry contains no edit function. The first condition rejects it before any search runs.

`1 → 2 → 4 → 5 → 6 → 7 → 8 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Use a public catalog.|
|2|`def search(term):`|Declare a search operation.|
|3|`return [key for key, text in catalog.items() if term in text]`|Return IDs containing the term.|
|4|`tools = {"search": search}`|Expose only search.|
|5|`request = {"name": "edit", "term": "replacement"}`|The registry contains no edit function. The first condition rejects it before any search runs.|
|6|`tool = tools.get(request.get("name"))`|Resolve its optional name.|
|7|`term = request.get("term")`|Read the proposed term.|
|8|`if tool is None or term not in ("return", "replacement"):`|Reject unknown tools or unsupported terms.|
|9|`print("unsupported")`|Report the refusal.|
|10|`else:`|Continue with a permitted pair.|
|11|`print(tool(term))`|Call the function and display its result.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Substitute an edit for a search and verify rejection before dispatch.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/124%20%E6%A3%80%E7%B4%A2%E5%B7%A5%E5%85%B7%E4%B8%8E%E6%9D%83%E9%99%90%E9%99%90%E5%88%B6.md) · [Contents](../SUMMARY.md) · [← 123](123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md) · [125 →](125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md)

[简体中文](../../book/108%20%E5%BC%95%E6%96%87%E4%B8%8E%E5%8E%9F%E6%96%87%E6%A0%B8%E5%AF%B9.md) · [Contents](../SUMMARY.md) · [← 107](107%20Why%20ranking%20can%20miss%20the%20answer.md) · [109 →](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md)

Part 16 · Retrieval, memory and workflows · 108 / 158

# 108　Tracing a citation to the original sentence

Before you start · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [107 Why ranking can miss the answer](107%20Why%20ranking%20can%20miss%20the%20answer.md)

An answer names a real policy. Does its quotation actually appear there? Separate three checks. Does the source exist? Does it contain the quoted words? Do those words support the full claim in context?

## Predict the output

[Source](../examples/108.py) · [Replay guide](../visualizations/README.md)

```python
sources = {"policy-4": "weekend self-service returns, staff service unavailable. "}
answer = {"source": "policy-4", "quote": "weekend self-service returns"}
excerpt = sources.get(answer["source"])
quote = answer["quote"].strip()
ok = excerpt is not None and bool(quote) and quote in excerpt
print("quote found" if ok else "review needed")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`sources = {"policy-4": "weekend self-service returns, staff service unavailable. "}`|Store authoritative text.|
|2|`answer = {"source": "policy-4", "quote": "weekend self-service returns"}`|Provide an ID and quotation.|
|3|`excerpt = sources.get(answer["source"])`|Look up the source.|
|4|`quote = answer["quote"].strip()`|Trim the proposed excerpt.|
|5|`ok = excerpt is not None and bool(quote) and quote in excerpt`|Check existence, content and inclusion.|
|6|`print("quote found" if ok else "review needed")`|Report whether it can be located.|

**Output**

```text
quote found
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

Resolve the source, reject empty quotes and search for the exact substring. This checks textual presence only. A fragment can still omit an important exception.

## What changes in this version?

What happens to the staffing claim?　[Exercise](../exercises/108.py)

```python
sources = {"policy-4": "weekend self-service returns, staff service unavailable. "}
answer = {"source": "policy-4", "quote": "staff on duty at weekends"}
excerpt = sources.get(answer["source"])
quote = answer["quote"].strip()
ok = excerpt is not None and bool(quote) and quote in excerpt
print("quote found" if ok else "review needed")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-answer = {"source": "policy-4", "quote": "weekend self-service returns"}
+answer = {"source": "policy-4", "quote": "staff on duty at weekends"}
```

```text
review needed
```

The source exists but the proposed sentence does not. The result requires review.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`sources = {"policy-4": "weekend self-service returns, staff service unavailable. "}`|Store authoritative text.|
|2|`answer = {"source": "policy-4", "quote": "staff on duty at weekends"}`|The source exists but the proposed sentence does not. The result requires review.|
|3|`excerpt = sources.get(answer["source"])`|Look up the source.|
|4|`quote = answer["quote"].strip()`|Trim the proposed excerpt.|
|5|`ok = excerpt is not None and bool(quote) and quote in excerpt`|Check existence, content and inclusion.|
|6|`print("quote found" if ok else "review needed")`|Report whether it can be located.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Keep the source ID and change the quote. Can the verifier detect the mismatch?

[Workshop](../appendix/studio.md) · 104 Can the citation be traced?

---

[简体中文](../../book/108%20%E5%BC%95%E6%96%87%E4%B8%8E%E5%8E%9F%E6%96%87%E6%A0%B8%E5%AF%B9.md) · [Contents](../SUMMARY.md) · [← 107](107%20Why%20ranking%20can%20miss%20the%20answer.md) · [109 →](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md)

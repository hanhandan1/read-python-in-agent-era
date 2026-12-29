[简体中文](../../book/110%20%E5%A4%9A%20Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E4%BA%A4%E6%8E%A5.md) · [Contents](../SUMMARY.md) · [← 109](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md) · [111 →](111%20Retries%20budgets%20and%20duplicate%20charges.md)

Part 16 · Retrieval, memory and workflows · 110 / 158

# 110　What agents pass to one another

Before you start · [103 Why a tool result needs a call ID](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md) · [109 How a state machine prevents skipped steps](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md)

A researcher proposes evidence and a reviewer checks it independently. What needs to cross the handoff? An effective handoff includes a claim, its evidence and the identity of the source. Give the reviewer a way to check independently.

## Predict the output

[Source](../examples/110.py) · [Replay guide](../visualizations/README.md)

```python
def researcher():
    return {"id": 4, "quote": "open weekends"}
def reviewer(candidate, records):
    source = records.get(candidate["id"])
    return source is not None and source == candidate["quote"]
archive = {4: "open weekends"}
draft = researcher()
approved = reviewer(draft, archive)
print("citation matches" if approved else "send back")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def researcher():`|Define the researcher.|
|2|`return {"id": 4, "quote": "open weekends"}`|Return a checkable claim.|
|3|`def reviewer(candidate, records):`|Define a reviewer with independent data.|
|4|`source = records.get(candidate["id"])`|Resolve the cited record.|
|5|`return source is not None and source == candidate["quote"]`|Require exact agreement.|
|6|`archive = {4: "open weekends"}`|Provide the archive.|
|7|`draft = researcher()`|Obtain a draft.|
|8|`approved = reviewer(draft, archive)`|Check it against the archive.|
|9|`print("citation matches" if approved else "send back")`|Report the review decision.|

**Output**

```text
citation matches
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 6 → 7 → 2 → 8 → 4 → 5 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

Pass a source ID and quote so the reviewer can consult a separate record. Two agents repeating the same unverified text would add little assurance.

## What changes in this version?

Which change forces the draft back?　[Exercise](../exercises/110.py)

```python
def researcher():
    return {"id": 4, "quote": "open weekends"}
def reviewer(candidate, records):
    source = records.get(candidate["id"])
    return source is not None and source == candidate["quote"]
archive = {4: "closed weekends"}
draft = researcher()
approved = reviewer(draft, archive)
print("citation matches" if approved else "send back")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-archive = {4: "open weekends"}
+archive = {4: "closed weekends"}
```

```text
send back
```

The authoritative record now says closed. The proposal still says open, so equality fails.

`1 → 3 → 6 → 7 → 2 → 8 → 4 → 5 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`def researcher():`|Define the researcher.|
|2|`return {"id": 4, "quote": "open weekends"}`|Return a checkable claim.|
|3|`def reviewer(candidate, records):`|Define a reviewer with independent data.|
|4|`source = records.get(candidate["id"])`|Resolve the cited record.|
|5|`return source is not None and source == candidate["quote"]`|Require exact agreement.|
|6|`archive = {4: "closed weekends"}`|The authoritative record now says closed. The proposal still says open, so equality fails.|
|7|`draft = researcher()`|Obtain a draft.|
|8|`approved = reviewer(draft, archive)`|Check it against the archive.|
|9|`print("citation matches" if approved else "send back")`|Report the review decision.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

A source changed under the same ID. Verify version or content during handoff.

[Workshop](../appendix/studio.md) · 106 What reaches the next agent?

---

[简体中文](../../book/110%20%E5%A4%9A%20Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E4%BA%A4%E6%8E%A5.md) · [Contents](../SUMMARY.md) · [← 109](109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md) · [111 →](111%20Retries%20budgets%20and%20duplicate%20charges.md)

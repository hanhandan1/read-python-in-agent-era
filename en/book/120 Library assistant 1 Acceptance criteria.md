[简体中文](../../book/120%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9C%80%E6%B1%82%E4%B8%8E%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 119](119%20Following%20tool%20permissions%20to%20side%20effects.md) · [121 →](121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md)

Part 18 · From snippets to a working project · 120 / 158

# 120　Library assistant 1 · Acceptance criteria

Before you start · [112 Evaluating changes with a fixed set of questions](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md) · [119 Following tool permissions to side effects](119%20Following%20tool%20permissions%20to%20side%20effects.md)

> Trace a successful run through the repository. Then ask where you would see evidence of a failure.

```mermaid
flowchart LR
    N0["Find entry point"] --> N1["Check input"] --> N2["Choose tool"] --> N3["Gather evidence"] --> N4["Verify output"]
```

Start the library assistant with acceptance cases. Include a question it must refuse to answer. Give each acceptance case a question, a reader scope and an expected evidence ID. A deliberate absence of evidence is a valid expectation.

## Predict the output

[Source](../examples/120.py) · [Replay guide](../visualizations/README.md)

```python
cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", None)]
def draft(question):
    return {"Sunday return": "R1", "roster": "R2"}.get(question)
for question, scope, expected in cases:
    result = draft(question)
    if result != expected:
        print("fix needed", scope, question)
print("checked", len(cases))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", None)]`|Define question, audience and expected ID.|
|2|`def draft(question):`|Declare a provisional lookup.|
|3|`return {"Sunday return": "R1", "roster": "R2"}.get(question)`|Return an ID without checking scope.|
|4|`for question, scope, expected in cases:`|Visit each contract case.|
|5|`result = draft(question)`|Run the draft.|
|6|`if result != expected:`|Compare with the expected result.|
|7|`print("fix needed", scope, question)`|Identify the failed requirement.|
|8|`print("checked", len(cases))`|Report coverage separately from success.|

**Output**

```text
fix needed public roster
checked 3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 4 → 5 → 3 → 6 → 4 → 5 → 3 → 6 → 7 → 4 → 5 → 3 → 6 → 4 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

The draft ignores scope and returns an internal roster. Comparing expected IDs catches a disclosure even when the answer appears useful.

## What changes in this version?

Why can a corrected expectation reveal a second defect?　[Exercise](../exercises/120.py)

```python
cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", "R3")]
def draft(question):
    return {"Sunday return": "R1", "roster": "R2"}.get(question)
for question, scope, expected in cases:
    result = draft(question)
    if result != expected:
        print("fix needed", scope, question)
print("checked", len(cases))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", None)]
+cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", "R3")]
```

```text
fix needed public roster
fix needed public replacement
checked 3
```

Replacement now requires R3. The draft lacks that entry, so the new failure joins the existing access failure.

`1 → 2 → 4 → 5 → 3 → 6 → 4 → 5 → 3 → 6 → 7 → 4 → 5 → 3 → 6 → 7 → 4 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`cases = [("Sunday return", "public", "R1"), ("roster", "public", None), ("replacement", "public", "R3")]`|Replacement now requires R3. The draft lacks that entry, so the new failure joins the existing access failure.|
|2|`def draft(question):`|Declare a provisional lookup.|
|3|`return {"Sunday return": "R1", "roster": "R2"}.get(question)`|Return an ID without checking scope.|
|4|`for question, scope, expected in cases:`|Visit each contract case.|
|5|`result = draft(question)`|Run the draft.|
|6|`if result != expected:`|Compare with the expected result.|
|7|`print("fix needed", scope, question)`|Identify the failed requirement.|
|8|`print("checked", len(cases))`|Report coverage separately from success.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Specify the expected source per question. Is an unsupported answer withheld?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/120%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9C%80%E6%B1%82%E4%B8%8E%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 119](119%20Following%20tool%20permissions%20to%20side%20effects.md) · [121 →](121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md)

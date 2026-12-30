[简体中文](../../book/126%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9B%86%E6%88%90%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 125](125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md) · [127 →](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)

Part 18 · From snippets to a working project · 126 / 158

# 126　Library assistant 7 · Rerunning tests after a merge

Before you start · [117 Turning a bug into a regression test](117%20Turning%20a%20bug%20into%20a%20regression%20test.md) · [125 Library assistant 6 · Citing the exact sentence](125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md)

Combine filtering, normalization, search and citation. A small source edit can break multiple promises at once. An integration test follows one question through all the components. The same data edit can change which record matches and what that record says.

## Predict the output

[Source](../examples/126.py) · [Replay guide](../visualizations/README.md)

```python
rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]
public = {k: t for k, scope, t in rows if scope == "public"}
def search(question):
    text = question.replace("Sunday", "weekend")
    words = [w for w in ("weekend", "return", "replacement", "roster") if w in text]
    return [k for k, t in public.items() if words and all(w in t for w in words)]
def answer(question):
    hits = search(question)
    if not hits:
        return "no evidence"
    if len(hits) > 1:
        return "check versions"
    key = hits[0]
    return f"[{key}]{public[key]}"
cases = [("Sunday return", "[R1]weekend self-service returns"), ("roster", "no evidence"), ("replacement", "[R3]replacement at front desk"), ("weekend replacement", "no evidence")]
for question, expected in cases:
    actual = answer(question)
    print(question, actual, "PASS" if actual == expected else "FAIL")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]`|Load tagged records.|
|2|`public = {k: t for k, scope, t in rows if scope == "public"}`|Exclude internal entries before searching.|
|3|`def search(question):`|Define the retriever.|
|4|`text = question.replace("Sunday", "weekend")`|Normalize Sunday.|
|5|`words = [w for w in ("weekend", "return", "replacement", "roster") if w in text]`|Identify recognized terms.|
|6|`return [k for k, t in public.items() if words and all(w in t for w in words)]`|Require at least one recognized word, then check that all recognized words occur in the same public record.|
|7|`def answer(question):`|Define the answering layer.|
|8|`hits = search(question)`|Retrieve candidate IDs.|
|9|`if not hits:`|Handle no hits.|
|10|`return "no evidence"`|Return the absence message.|
|11|`if len(hits) > 1:`|Detect competing sources.|
|12|`return "check versions"`|Defer to review.|
|13|`key = hits[0]`|Select a unique match.|
|14|`return f"[{key}]{public[key]}"`|Quote the public record.|
|15|`cases = [("Sunday return", "[R1]weekend self-service returns"), ("roster", "no evidence"), ("replacement", "[R3]replacement at front desk"), ("weekend replacement", "no evidence")]`|Specify four expected responses.|
|16|`for question, expected in cases:`|Visit every case.|
|17|`actual = answer(question)`|Run the integrated path.|
|18|`print(question, actual, "PASS" if actual == expected else "FAIL")`|Report the question, observed answer and verdict.|

**Output**

```text
Sunday return [R1]weekend self-service returns PASS
roster no evidence PASS
replacement [R3]replacement at front desk PASS
weekend replacement no evidence PASS
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 2 → 2 → 3 → 7 → 15 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 11 → 13 → 14 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 9 → 10 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 11 → 13 → 14 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 10 → 18 → 16`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `replace`　Return a copy with matching substrings replaced. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

Run positive, restricted, replacement and combined questions together. Compare exact text as well as the chosen ID. Inspect the evidence before deciding whether a changed expectation is justified.

## What changes in this version?

Why do two checks fail after adding weekend to R3?　[Exercise](../exercises/126.py)

```python
rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "weekend replacement at front desk")]
public = {k: t for k, scope, t in rows if scope == "public"}
def search(question):
    text = question.replace("Sunday", "weekend")
    words = [w for w in ("weekend", "return", "replacement", "roster") if w in text]
    return [k for k, t in public.items() if words and all(w in t for w in words)]
def answer(question):
    hits = search(question)
    if not hits:
        return "no evidence"
    if len(hits) > 1:
        return "check versions"
    key = hits[0]
    return f"[{key}]{public[key]}"
cases = [("Sunday return", "[R1]weekend self-service returns"), ("roster", "no evidence"), ("replacement", "[R3]replacement at front desk"), ("weekend replacement", "no evidence")]
for question, expected in cases:
    actual = answer(question)
    print(question, actual, "PASS" if actual == expected else "FAIL")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "replacement at front desk")]
+rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "weekend replacement at front desk")]
```

```text
Sunday return [R1]weekend self-service returns PASS
roster no evidence PASS
replacement [R3]weekend replacement at front desk FAIL
weekend replacement [R3]weekend replacement at front desk FAIL
```

The replacement quote now differs from its expected wording. The combined question also gains a match where none was expected. The roster remains hidden.

`1 → 2 → 2 → 2 → 2 → 3 → 7 → 15 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 11 → 13 → 14 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 9 → 10 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 11 → 13 → 14 → 18 → 16 → 17 → 8 → 4 → 5 → 5 → 5 → 5 → 5 → 6 → 6 → 6 → 6 → 6 → 6 → 6 → 6 → 9 → 11 → 13 → 14 → 18 → 16`

|Line|Source|What happens|
|---:|---|---|
|1|`rows = [("R1", "public", "weekend self-service returns"), ("R2", "internal", "roster"), ("R3", "public", "weekend replacement at front desk")]`|The replacement quote now differs from its expected wording. The combined question also gains a match where none was expected. The roster remains hidden.|
|2|`public = {k: t for k, scope, t in rows if scope == "public"}`|Exclude internal entries before searching.|
|3|`def search(question):`|Define the retriever.|
|4|`text = question.replace("Sunday", "weekend")`|Normalize Sunday.|
|5|`words = [w for w in ("weekend", "return", "replacement", "roster") if w in text]`|Identify recognized terms.|
|6|`return [k for k, t in public.items() if words and all(w in t for w in words)]`|Require at least one recognized word, then check that all recognized words occur in the same public record.|
|7|`def answer(question):`|Define the answering layer.|
|8|`hits = search(question)`|Retrieve candidate IDs.|
|9|`if not hits:`|Handle no hits.|
|10|`return "no evidence"`|Return the absence message.|
|11|`if len(hits) > 1:`|Detect competing sources.|
|12|`return "check versions"`|Defer to review.|
|13|`key = hits[0]`|Select a unique match.|
|14|`return f"[{key}]{public[key]}"`|Quote the public record.|
|15|`cases = [("Sunday return", "[R1]weekend self-service returns"), ("roster", "no evidence"), ("replacement", "[R3]replacement at front desk"), ("weekend replacement", "no evidence")]`|Specify four expected responses.|
|16|`for question, expected in cases:`|Visit every case.|
|17|`actual = answer(question)`|Run the integrated path.|
|18|`print(question, actual, "PASS" if actual == expected else "FAIL")`|Report the question, observed answer and verdict.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `replace`　Return a copy with matching substrings replaced. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Part review

How can you demonstrate understanding of a repository?

<details><summary>Suggested approach</summary>

Trace the entry and data flow. Predict which test a minimal change breaks, then check the observed result.

</details>

## Independent review

Compare search in this chapter with propose in the library project for “night return”. Which keyword survives extraction? Why does the project stop?

[Workshop](../appendix/studio.md) · 011 Which modules take part?

---

[简体中文](../../book/126%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9B%86%E6%88%90%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 125](125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md) · [127 →](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)

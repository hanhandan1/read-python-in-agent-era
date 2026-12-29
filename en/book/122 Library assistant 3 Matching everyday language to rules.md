[简体中文](../../book/122%20%E9%97%AE%E5%8F%A5%E8%A7%84%E8%8C%83%E5%8C%96%E4%B8%8E%E6%A3%80%E7%B4%A2.md) · [Contents](../SUMMARY.md) · [← 121](121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md) · [123 →](123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md)

Part 18 · From snippets to a working project · 122 / 158

# 122　Library assistant 3 · Matching everyday language to rules

Before you start · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [121 Library assistant 2 · Filtering by access rights](121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md)

Readers say Sunday while the policy says weekend. Normalize the question before looking for evidence. Normalization can turn several common phrases into one controlled term. It can also discard a constraint, so test unsupported language separately.

## Predict the output

[Source](../examples/122.py) · [Replay guide](../visualizations/README.md)

```python
catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
question = "Can I return on Sunday?"
normalized = question.replace("Sunday", "weekend")
terms = [word for word in ("weekend", "return", "replacement") if word in normalized]
matches = []
for key, text in catalog.items():
    if terms and all(word in text for word in terms):
        matches.append(key)
print(terms, matches)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Start with public evidence.|
|2|`question = "Can I return on Sunday?"`|Supply a natural question.|
|3|`normalized = question.replace("Sunday", "weekend")`|Map Sunday to weekend.|
|4|`terms = [word for word in ("weekend", "return", "replacement") if word in normalized]`|Extract controlled terms.|
|5|`matches = []`|Collect matching IDs.|
|6|`for key, text in catalog.items():`|Inspect each record.|
|7|`if terms and all(word in text for word in terms):`|Require evidence for every term.|
|8|`matches.append(key)`|Save a matching reference.|
|9|`print(terms, matches)`|Inspect terms alongside hits.|

**Output**

```text
['weekend', 'return'] ['R1']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6 → 7 → 7 → 7 → 7 → 8 → 6 → 7 → 7 → 6 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `replace`　Return a copy with matching substrings replaced. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Require at least one recognized term because all over an empty iterable is True. A keyword match alone cannot interpret negation or settle conflicting policies.

## What changes in this version?

Will a seat reservation question match every rule?　[Exercise](../exercises/122.py)

```python
catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}
question = "Can I reserve a seat?"
normalized = question.replace("Sunday", "weekend")
terms = [word for word in ("weekend", "return", "replacement") if word in normalized]
matches = []
for key, text in catalog.items():
    if terms and all(word in text for word in terms):
        matches.append(key)
print(terms, matches)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-question = "Can I return on Sunday?"
+question = "Can I reserve a seat?"
```

```text
[] []
```

It contributes no recognized terms. The explicit nonempty guard prevents any match.

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5 → 6 → 7 → 6 → 7 → 6 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`catalog = {"R1": "weekend self-service returns", "R3": "replacement at front desk"}`|Start with public evidence.|
|2|`question = "Can I reserve a seat?"`|It contributes no recognized terms. The explicit nonempty guard prevents any match.|
|3|`normalized = question.replace("Sunday", "weekend")`|Map Sunday to weekend.|
|4|`terms = [word for word in ("weekend", "return", "replacement") if word in normalized]`|Extract controlled terms.|
|5|`matches = []`|Collect matching IDs.|
|6|`for key, text in catalog.items():`|Inspect each record.|
|7|`if terms and all(word in text for word in terms):`|Require evidence for every term.|
|8|`matches.append(key)`|Save a matching reference.|
|9|`print(terms, matches)`|Inspect terms alongside hits.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `replace`　Return a copy with matching substrings replaced. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `all`　Stop at the first falsy item. Empty input gives True. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Ask a new question outside the supported topics. Check that no old topic is forced.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/122%20%E9%97%AE%E5%8F%A5%E8%A7%84%E8%8C%83%E5%8C%96%E4%B8%8E%E6%A3%80%E7%B4%A2.md) · [Contents](../SUMMARY.md) · [← 121](121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md) · [123 →](123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md)

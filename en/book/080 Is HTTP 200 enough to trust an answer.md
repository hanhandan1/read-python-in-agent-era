[简体中文](../../book/080%20HTTP%20%E7%8A%B6%E6%80%81%E4%B8%8E%E5%93%8D%E5%BA%94%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [081 →](081%20Does%20an%20empty%20page%20end%20the%20search.md)

Part 12 · Network requests and databases · 80 / 158

# 080　Is HTTP 200 enough to trust an answer?

Before you start · [063 Validating an unknown page count](063%20Validating%20an%20unknown%20page%20count.md) · [079 When is an HTTP request actually sent?](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

A successful HTTP status may still carry an unusable answer. Inspect status, syntax and shape separately. Check transport success, the HTTP status and the application contract in order. A bodyless response deserves a separate path before a JSON decoder sees it.

## Predict the output

[Source](../examples/080.py) · [Replay guide](../visualizations/README.md)

```python
import json
def classify(status, body):
    if status == 204:
        return "no body"
    if not 200 <= status < 300:
        return "check request"
    data = json.loads(body)
    if isinstance(data, dict) and isinstance(data.get("answer"), str):
        return data["answer"]
    return "wrong field type"
print(classify(200, '{"answer": 7}'))
print(classify(204, ""))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Import the parser.|
|2|`def classify(status, body):`|Accept status and body.|
|3|`if status == 204:`|Recognize no content.|
|4|`return "no body"`|Exit before parsing.|
|5|`if not 200 <= status < 300:`|Reject other status classes.|
|6|`return "check request"`|Report a request problem.|
|7|`data = json.loads(body)`|Decode JSON.|
|8|`if isinstance(data, dict) and isinstance(data.get("answer"), str):`|Require a mapping and a text field.|
|9|`return data["answer"]`|Return a checked answer.|
|10|`return "wrong field type"`|Explain a shape mismatch.|
|11|`print(classify(200, '{"answer": 7}'))`|Test a numeric answer.|
|12|`print(classify(204, ""))`|Test a bodyless response.|

**Output**

```text
wrong field type
no body
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 11 → 3 → 5 → 7 → 8 → 10 → 12 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Handle an empty response before decoding. A JSON number and a JSON string have different types. Malformed JSON would need additional error handling.

## What changes in this version?

Does quoting seven change the status?　[Exercise](../exercises/080.py)

```python
import json
def classify(status, body):
    if status == 204:
        return "no body"
    if not 200 <= status < 300:
        return "check request"
    data = json.loads(body)
    if isinstance(data, dict) and isinstance(data.get("answer"), str):
        return data["answer"]
    return "wrong field type"
print(classify(200, '{"answer": "7"}'))
print(classify(204, ""))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -11 +11 @@
-print(classify(200, '{"answer": 7}'))
+print(classify(200, '{"answer": "7"}'))
```

```text
7
no body
```

The status stays 200. The field now meets the string contract and passes. The empty response still skips decoding.

`1 → 2 → 11 → 3 → 5 → 7 → 8 → 9 → 12 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Import the parser.|
|2|`def classify(status, body):`|Accept status and body.|
|3|`if status == 204:`|Recognize no content.|
|4|`return "no body"`|Exit before parsing.|
|5|`if not 200 <= status < 300:`|Reject other status classes.|
|6|`return "check request"`|Report a request problem.|
|7|`data = json.loads(body)`|Decode JSON.|
|8|`if isinstance(data, dict) and isinstance(data.get("answer"), str):`|Require a mapping and a text field.|
|9|`return data["answer"]`|Return a checked answer.|
|10|`return "wrong field type"`|Explain a shape mismatch.|
|11|`print(classify(200, '{"answer": "7"}'))`|The status stays 200. The field now meets the string contract and passes. The empty response still skips decoding.|
|12|`print(classify(204, ""))`|Test a bodyless response.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `dict`　Map unique hashable keys to values. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Validate fields after HTTP success. Numeric text is still text.

[Workshop](../appendix/studio.md) · 077 Does success guarantee a valid body?

---

[简体中文](../../book/080%20HTTP%20%E7%8A%B6%E6%80%81%E4%B8%8E%E5%93%8D%E5%BA%94%E6%A0%A1%E9%AA%8C.md) · [Contents](../SUMMARY.md) · [← 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [081 →](081%20Does%20an%20empty%20page%20end%20the%20search.md)

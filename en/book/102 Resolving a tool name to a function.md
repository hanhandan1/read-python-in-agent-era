[简体中文](../../book/102%20%E5%B7%A5%E5%85%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E5%88%86%E6%B4%BE.md) · [Contents](../SUMMARY.md) · [← 101](101%20Required%20fields%20in%20a%20tool%20description.md) · [103 →](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md)

Part 15 · Tool calls and the agent loop · 102 / 158

# 102　Resolving a tool name to a function

Before you start · [054 How a decorator with arguments is built](054%20How%20a%20decorator%20with%20arguments%20is%20built.md) · [101 Required fields in a tool description](101%20Required%20fields%20in%20a%20tool%20description.md)

A model proposes a function by name. Who decides whether it can run? A registry maps public names to known functions. A proposed name is input data. The host remains responsible for deciding whether to call anything.

## Predict the output

[Source](../examples/102.py) · [Replay guide](../visualizations/README.md)

```python
def count(text):
    return len(text)
tools = {"count": count}
call = {"name": "count", "text": "TOC"}
tool = tools.get(call["name"])
if tool is not None and isinstance(call["text"], str):
    print(tool(call["text"]))
else:
    print("request denied")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def count(text):`|Define the only operation.|
|2|`return len(text)`|Return the character count.|
|3|`tools = {"count": count}`|Register a function reference.|
|4|`call = {"name": "count", "text": "TOC"}`|Receive a proposed call.|
|5|`tool = tools.get(call["name"])`|Resolve its name.|
|6|`if tool is not None and isinstance(call["text"], str):`|Check availability and text type.|
|7|`print(tool(call["text"]))`|Invoke the approved function.|
|8|`else:`|Handle other proposals.|
|9|`print("request denied")`|Report denial.|

**Output**

```text
3
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 5 → 6 → 7 → 2`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

The host looks up a callable in an explicit registry and checks the input. Production tools also need authorization for the requested resource and side effects.

## What changes in this version?

Can a proposed publish action create a new tool?　[Exercise](../exercises/102.py)

```python
def count(text):
    return len(text)
tools = {"count": count}
call = {"name": "publish", "text": "TOC"}
tool = tools.get(call["name"])
if tool is not None and isinstance(call["text"], str):
    print(tool(call["text"]))
else:
    print("request denied")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-call = {"name": "count", "text": "TOC"}
+call = {"name": "publish", "text": "TOC"}
```

```text
request denied
```

No callable is registered under that name. The refusal branch runs without executing a tool.

`1 → 3 → 4 → 5 → 6 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`def count(text):`|Define the only operation.|
|2|`return len(text)`|Return the character count.|
|3|`tools = {"count": count}`|Register a function reference.|
|4|`call = {"name": "publish", "text": "TOC"}`|No callable is registered under that name. The refusal branch runs without executing a tool.|
|5|`tool = tools.get(call["name"])`|Resolve its name.|
|6|`if tool is not None and isinstance(call["text"], str):`|Check availability and text type.|
|7|`print(tool(call["text"]))`|Invoke the approved function.|
|8|`else:`|Handle other proposals.|
|9|`print("request denied")`|Report denial.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Independent review

Propose an unregistered name and locate the guard preventing dispatch.

[Workshop](../appendix/studio.md) · 099 Can an unknown tool run?

---

[简体中文](../../book/102%20%E5%B7%A5%E5%85%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E5%88%86%E6%B4%BE.md) · [Contents](../SUMMARY.md) · [← 101](101%20Required%20fields%20in%20a%20tool%20description.md) · [103 →](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md)

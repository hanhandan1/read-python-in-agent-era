[简体中文](../../book/059%20TypedDict%20%E4%B8%8E%E5%8F%AF%E9%80%89%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 058](058%20Optional%20arguments%20and%20nullable%20values.md) · [060 →](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)

Part 9 · Type hints and data boundaries · 59 / 158

# 059　Describing a dictionary with TypedDict

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [058 Optional arguments and nullable values](058%20Optional%20arguments%20and%20nullable%20values.md)

A search hit needs a title but may lack attribution. Distinguish a missing key from an empty string. A record can require a field, permit its absence or allow a present field to contain None. Those are separate design choices.

## Predict the output

[Source](../examples/059.py) · [Replay guide](../visualizations/README.md)

```python
from typing import TypedDict, NotRequired
class Hit(TypedDict):
    title: str
    source: NotRequired[str]
hit: Hit = {"title": "Sea"}
print(hit["title"], hit.get("source", "unknown source"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import TypedDict, NotRequired`|Import the schema annotations.|
|2|`class Hit(TypedDict):`|Declare the record shape.|
|3|`title: str`|Require a text title.|
|4|`source: NotRequired[str]`|Allow source to be absent.|
|5|`hit: Hit = {"title": "Sea"}`|Construct an ordinary dictionary.|
|6|`print(hit["title"], hit.get("source", "unknown source"))`|Read required and optional fields differently.|

**Output**

```text
Sea unknown source
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `TypedDict`　Describe expected keys and value types to a type checker. [↗ 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `NotRequired`　Allow a TypedDict key to be absent. [↗ 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

TypedDict describes a mapping to type checkers. NotRequired concerns presence. Normal dictionary access rules still apply at runtime.

## What changes in this version?

Will an empty source trigger the fallback?　[Exercise](../exercises/059.py)

```python
from typing import TypedDict, NotRequired
class Hit(TypedDict):
    title: str
    source: NotRequired[str]
hit: Hit = {"title": "Sea", "source": ""}
print(hit["title"], hit.get("source", "unknown source"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-hit: Hit = {"title": "Sea"}
+hit: Hit = {"title": "Sea", "source": ""}
```

```text
Sea 
```

The key exists, so get returns its empty value. Only the title and separator remain visible.

`1 → 2 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import TypedDict, NotRequired`|Import the schema annotations.|
|2|`class Hit(TypedDict):`|Declare the record shape.|
|3|`title: str`|Require a text title.|
|4|`source: NotRequired[str]`|Allow source to be absent.|
|5|`hit: Hit = {"title": "Sea", "source": ""}`|The key exists, so get returns its empty value. Only the title and separator remain visible.|
|6|`print(hit["title"], hit.get("source", "unknown source"))`|Read required and optional fields differently.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `TypedDict`　Describe expected keys and value types to a type checker. [↗ 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `NotRequired`　Allow a TypedDict key to be absent. [↗ 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

Test citation formatting with missing attribution and empty text.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/059%20TypedDict%20%E4%B8%8E%E5%8F%AF%E9%80%89%E9%94%AE.md) · [Contents](../SUMMARY.md) · [← 058](058%20Optional%20arguments%20and%20nullable%20values.md) · [060 →](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)

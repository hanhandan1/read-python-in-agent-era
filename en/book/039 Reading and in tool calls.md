[简体中文](../../book/039%20%E5%8F%AF%E5%8F%98%E5%8F%82%E6%95%B0%E4%B8%8E%E5%8F%82%E6%95%B0%E8%A7%A3%E5%8C%85.md) · [Contents](../SUMMARY.md) · [← 038](038%20Capturing%20the%20middle%20items%20with%20a%20star.md) · [040 →](040%20The%20key%20function%20behind%20a%20sort.md)

Part 6 · Unpacking compact expressions · 39 / 158

# 039　Reading * and ** in tool calls

Before you start · [030 Matching positional and keyword arguments](030%20Matching%20positional%20and%20keyword%20arguments.md) · [038 Capturing the middle items with a star](038%20Capturing%20the%20middle%20items%20with%20a%20star.md)

A tool wrapper accepts arbitrary terms and options. Read the stars at both ends of the call. Read the same star differently depending on whether you are looking at a definition or a call. In particular, passing a list as one argument preserves a level of nesting.

## Predict the output

[Source](../examples/039.py) · [Replay guide](../visualizations/README.md)

```python
def describe(tool, *args, **kwargs):
    print(tool, args)
    print(kwargs, kwargs.get("limit", 5))
terms = ["function", "argument"]
options = {"limit": 2}
describe("find", *terms, **options)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def describe(tool, *args, **kwargs):`|Reserve the tool name and collect extras.|
|2|`print(tool, args)`|Display the positional tuple.|
|3|`print(kwargs, kwargs.get("limit", 5))`|Read a keyword with a fallback.|
|4|`terms = ["function", "argument"]`|Prepare two terms.|
|5|`options = {"limit": 2}`|Set the result limit.|
|6|`describe("find", *terms, **options)`|Expand both collections.|

**Output**

```text
find ('function', 'argument')
{'limit': 2} 2
```

<details><summary>Main-thread line events</summary>

`1 → 4 → 5 → 6 → 2 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

## Why it works

At a call, one star distributes an iterable into positional arguments and two distribute a mapping into keywords. Parameters with stars collect those arguments again.

## What changes in this version?

What shape does args have without the first star?　[Exercise](../exercises/039.py)

```python
def describe(tool, *args, **kwargs):
    print(tool, args)
    print(kwargs, kwargs.get("limit", 5))
terms = ["function", "argument"]
options = {"limit": 2}
describe("find", terms, **options)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-describe("find", *terms, **options)
+describe("find", terms, **options)
```

```text
find (['function', 'argument'],)
{'limit': 2} 2
```

The entire list occupies one position in a one-element tuple. Keyword options still arrive separately.

`1 → 4 → 5 → 6 → 2 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`def describe(tool, *args, **kwargs):`|Reserve the tool name and collect extras.|
|2|`print(tool, args)`|Display the positional tuple.|
|3|`print(kwargs, kwargs.get("limit", 5))`|Read a keyword with a fallback.|
|4|`terms = ["function", "argument"]`|Prepare two terms.|
|5|`options = {"limit": 2}`|Set the result limit.|
|6|`describe("find", terms, **options)`|The entire list occupies one position in a one-element tuple. Keyword options still arrive separately.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)

</details>

## Independent review

Count the arguments in a call. A single sequence and several unpacked positional arguments bind differently.

[Workshop](../appendix/studio.md) · 049 How are keyword arguments unpacked?

---

[简体中文](../../book/039%20%E5%8F%AF%E5%8F%98%E5%8F%82%E6%95%B0%E4%B8%8E%E5%8F%82%E6%95%B0%E8%A7%A3%E5%8C%85.md) · [Contents](../SUMMARY.md) · [← 038](038%20Capturing%20the%20middle%20items%20with%20a%20star.md) · [040 →](040%20The%20key%20function%20behind%20a%20sort.md)

[简体中文](../../book/115%20Traceback%20%E5%BC%82%E5%B8%B8%E5%AE%9A%E4%BD%8D.md) · [Contents](../SUMMARY.md) · [← 114](114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md) · [116 →](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

Part 17 · Reviewing changes and testing fixes · 115 / 158

# 115　Finding the error in a traceback

Before you start · [027 How exceptions change control flow](027%20How%20exceptions%20change%20control%20flow.md) · [113 Following calls from entry point to data source](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

An exception surfaces at a load call. Which frame actually failed? A traceback links active calls to the exception. Check both the failing operation and the earlier boundary where the input first became invalid.

## Predict the output

[Source](../examples/115.py) · [Replay guide](../visualizations/README.md)

```python
import traceback
def parse(raw):
    return int(raw)
def load(raw):
    return parse(raw)
try:
    print(load("ten"))
except ValueError as error:
    frames = traceback.extract_tb(error.__traceback__)
    print(type(error).__name__, [f.name for f in frames[-2:]])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import traceback`|Load the traceback helpers.|
|2|`def parse(raw):`|Define the parser.|
|3|`return int(raw)`|Attempt integer conversion.|
|4|`def load(raw):`|Define its caller.|
|5|`return parse(raw)`|Forward the raw value.|
|6|`try:`|Protect the call.|
|7|`print(load("ten"))`|Supply a word.|
|8|`except ValueError as error:`|Capture the conversion error.|
|9|`frames = traceback.extract_tb(error.__traceback__)`|Extract ordered frame summaries.|
|10|`print(type(error).__name__, [f.name for f in frames[-2:]])`|Show the two innermost names.|

**Output**

```text
ValueError ['load', 'parse']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 4 → 6 → 7 → 5 → 3 → 8 → 9 → 10 → 10 → 10`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `extract_tb`　Summarize traceback frames in call order. [↗ 115](115%20Finding%20the%20error%20in%20a%20traceback.md)
- `__traceback__`　A chain of execution frames attached to an exception. [↗ 115](115%20Finding%20the%20error%20in%20a%20traceback.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Read the exception type, then follow the deepest relevant frame back to the caller that supplied the input. A traceback describes execution history, not necessarily the location of the bad assumption.

## What changes in this version?

Why does the traceback disappear for digits?　[Exercise](../exercises/115.py)

```python
import traceback
def parse(raw):
    return int(raw)
def load(raw):
    return parse(raw)
try:
    print(load("10"))
except ValueError as error:
    frames = traceback.extract_tb(error.__traceback__)
    print(type(error).__name__, [f.name for f in frames[-2:]])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -7 +7 @@
-    print(load("ten"))
+    print(load("10"))
```

```text
10
```

Conversion succeeds. The caller prints ten and the exception handler never runs.

`1 → 2 → 4 → 6 → 7 → 5 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`import traceback`|Load the traceback helpers.|
|2|`def parse(raw):`|Define the parser.|
|3|`return int(raw)`|Attempt integer conversion.|
|4|`def load(raw):`|Define its caller.|
|5|`return parse(raw)`|Forward the raw value.|
|6|`try:`|Protect the call.|
|7|`print(load("10"))`|Conversion succeeds. The caller prints ten and the exception handler never runs.|
|8|`except ValueError as error:`|Capture the conversion error.|
|9|`frames = traceback.extract_tb(error.__traceback__)`|Extract ordered frame summaries.|
|10|`print(type(error).__name__, [f.name for f in frames[-2:]])`|Show the two innermost names.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `extract_tb`　Summarize traceback frames in call order. [↗ 115](115%20Finding%20the%20error%20in%20a%20traceback.md)
- `__traceback__`　A chain of execution frames attached to an exception. [↗ 115](115%20Finding%20the%20error%20in%20a%20traceback.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Locate the failing conversion, then walk up to its caller.

[Workshop](../appendix/studio.md) · 110 Where did the exception originate?

---

[简体中文](../../book/115%20Traceback%20%E5%BC%82%E5%B8%B8%E5%AE%9A%E4%BD%8D.md) · [Contents](../SUMMARY.md) · [← 114](114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md) · [116 →](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

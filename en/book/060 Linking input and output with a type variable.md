[简体中文](../../book/060%20TypeVar%20%E4%B8%8E%E6%B3%9B%E5%9E%8B.md) · [Contents](../SUMMARY.md) · [← 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md) · [061 →](061%20Expressing%20caller%20requirements%20with%20Protocol.md)

Part 9 · Type hints and data boundaries · 60 / 158

# 060　Linking input and output with a type variable

Before you start · [057 What do type annotations guarantee?](057%20What%20do%20type%20annotations%20guarantee.md)

One selector returns numbers for pages and text for labels. How can its signature preserve that relation? A generic operation expresses the same relationship over many element types. The caller should be able to infer the type returned from the type supplied.

## Predict the output

[Source](../examples/060.py) · [Replay guide](../visualizations/README.md)

```python
from typing import TypeVar
T = TypeVar("T")
def first(items: list[T]) -> T:
    return items[0]
pages = [7, 8]
labels = ["contents", "body"]
print(first(pages) + 1, first(labels))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import TypeVar`|Import the generic placeholder.|
|2|`T = TypeVar("T")`|Create a type variable.|
|3|`def first(items: list[T]) -> T:`|Link list elements to the return value.|
|4|`return items[0]`|Read position zero.|
|5|`pages = [7, 8]`|Supply integers.|
|6|`labels = ["contents", "body"]`|Supply strings.|
|7|`print(first(pages) + 1, first(labels))`|Use each result according to its type.|

**Output**

```text
8 contents
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 5 → 6 → 7 → 4 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `TypeVar`　Relate types across a generic signature. [↗ 060](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

A type variable links the element type to the return type. It cannot prove a list is nonempty or that the intended index was chosen.

## What changes in this version?

Can a type-correct implementation return the wrong item?　[Exercise](../exercises/060.py)

```python
from typing import TypeVar
T = TypeVar("T")
def first(items: list[T]) -> T:
    return items[-1]
pages = [7, 8]
labels = ["contents", "body"]
print(first(pages) + 1, first(labels))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-    return items[0]
+    return items[-1]
```

```text
9 body
```

Yes. Index minus one selects the last element. The number becomes nine after addition and the label becomes body.

`1 → 2 → 3 → 5 → 6 → 7 → 4 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import TypeVar`|Import the generic placeholder.|
|2|`T = TypeVar("T")`|Create a type variable.|
|3|`def first(items: list[T]) -> T:`|Link list elements to the return value.|
|4|`return items[-1]`|Yes. Index minus one selects the last element. The number becomes nine after addition and the label becomes body.|
|5|`pages = [7, 8]`|Supply integers.|
|6|`labels = ["contents", "body"]`|Supply strings.|
|7|`print(first(pages) + 1, first(labels))`|Use each result according to its type.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `TypeVar`　Relate types across a generic signature. [↗ 060](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `-`　Subtract numbers or sets, or negate a number. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

A generic element type cannot tell first from last. Assert the selected value.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/060%20TypeVar%20%E4%B8%8E%E6%B3%9B%E5%9E%8B.md) · [Contents](../SUMMARY.md) · [← 059](059%20Describing%20a%20dictionary%20with%20TypedDict.md) · [061 →](061%20Expressing%20caller%20requirements%20with%20Protocol.md)

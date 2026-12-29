[简体中文](../../book/031%20%E5%8F%AF%E5%8F%98%E9%BB%98%E8%AE%A4%E5%8F%82%E6%95%B0.md) · [Contents](../SUMMARY.md) · [← 030](030%20Matching%20positional%20and%20keyword%20arguments.md) · [032 →](032%20Checking%20every%20return%20path.md)

Part 5 · From arguments to return values · 31 / 158

# 031　How a default list remembers the previous user

Before you start · [017 When does a list change in place?](017%20When%20does%20a%20list%20change%20in%20place.md) · [030 Matching positional and keyword arguments](030%20Matching%20positional%20and%20keyword%20arguments.md)

Two people ask unrelated questions. Why might the first history acquire the second question? A default expression is evaluated when the definition runs. Compare two calls made after a single definition with two calls that each pass a separate list.

## Predict the output

[Source](../examples/031.py) · [Replay guide](../visualizations/README.md)

```python
def remember(text, history=[]):
    history.append(text)
    return history
first = remember("question A")
second = remember("question B")
print(first, second, first is second)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def remember(text, history=[]):`|Allocate the default once.|
|2|`history.append(text)`|Mutate the supplied history.|
|3|`return history`|Return that very list.|
|4|`first = remember("question A")`|Use the default for A.|
|5|`second = remember("question B")`|Reuse it for B.|
|6|`print(first, second, first is second)`|Compare contents and identity after both calls.|

**Output**

```text
['question A', 'question B'] ['question A', 'question B'] True
```

<details><summary>Main-thread line events</summary>

`1 → 4 → 2 → 3 → 5 → 2 → 3 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

## Why it works

The default list is created when def runs. Every call omitting history receives the same object. Use None and create a fresh list inside when histories must be separate.

## What changes in this version?

What does an explicit empty list change?　[Exercise](../exercises/031.py)

```python
def remember(text, history=[]):
    history.append(text)
    return history
first = remember("question A")
second = remember("question B", history=[])
print(first, second, first is second)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-second = remember("question B")
+second = remember("question B", history=[])
```

```text
['question A'] ['question B'] False
```

The second call now appends to a distinct object. first retains only question A and the identity test fails.

`1 → 4 → 2 → 3 → 5 → 2 → 3 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`def remember(text, history=[]):`|Allocate the default once.|
|2|`history.append(text)`|Mutate the supplied history.|
|3|`return history`|Return that very list.|
|4|`first = remember("question A")`|Use the default for A.|
|5|`second = remember("question B", history=[])`|The second call now appends to a distinct object. first retains only question A and the identity test fails.|
|6|`print(first, second, first is second)`|Compare contents and identity after both calls.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

</details>

## Independent review

Simulate two users. A default list created at definition time can carry state across calls.

[Workshop](../appendix/studio.md) · 053 Why does the default retain state?

---

[简体中文](../../book/031%20%E5%8F%AF%E5%8F%98%E9%BB%98%E8%AE%A4%E5%8F%82%E6%95%B0.md) · [Contents](../SUMMARY.md) · [← 030](030%20Matching%20positional%20and%20keyword%20arguments.md) · [032 →](032%20Checking%20every%20return%20path.md)

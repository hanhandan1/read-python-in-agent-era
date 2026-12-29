[简体中文](../../book/086%20%E7%BA%BF%E7%A8%8B%E6%B1%A0%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BB%93%E6%9E%9C.md) · [Contents](../SUMMARY.md) · [← 085](085%20Who%20is%20waiting%20for%20whom.md) · [087 →](087%20Process%20boundaries%20and%20the%20GIL.md)

Part 13 · Concurrency, async and timing · 86 / 158

# 086　Collecting results from a thread pool

Before you start · [040 The key function behind a sort](040%20The%20key%20function%20behind%20a%20sort.md) · [085 Who is waiting for whom?](085%20Who%20is%20waiting%20for%20whom.md)

Two workers clean three titles. In what order will the caller see results? A thread pool reuses a bounded number of workers. Submission, completion and consumption can happen in different orders.

## Predict the output

[Source](../examples/086.py) · [Replay guide](../visualizations/README.md)

```python
from concurrent.futures import ThreadPoolExecutor
titles = [" contents", "preface ", " index "]
with ThreadPoolExecutor(max_workers=2) as pool:
    results = pool.map(str.strip, titles)
    print(list(results))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from concurrent.futures import ThreadPoolExecutor`|Import a thread pool.|
|2|`titles = [" contents", "preface ", " index "]`|Pad different sides.|
|3|`with ThreadPoolExecutor(max_workers=2) as pool:`|Limit the pool to two workers.|
|4|`results = pool.map(str.strip, titles)`|Submit the cleaning function across titles.|
|5|`print(list(results))`|Consume the ordered results.|

**Output**

```text
['contents', 'preface', 'index']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `ThreadPoolExecutor`　Run submitted functions in a pool of threads. [↗ 086](086%20Collecting%20results%20from%20a%20thread%20pool.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `map`　Apply a callable across inputs and iterate results in input order. [↗ 086](086%20Collecting%20results%20from%20a%20thread%20pool.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

## Why it works

The pool can overlap work, but map yields in input order. Consuming the iterator surfaces worker errors. Leaving the context waits for shutdown.

## What changes in this version?

Which titles keep trailing spaces?　[Exercise](../exercises/086.py)

```python
from concurrent.futures import ThreadPoolExecutor
titles = [" contents", "preface ", " index "]
with ThreadPoolExecutor(max_workers=2) as pool:
    results = pool.map(str.lstrip, titles)
    print(list(results))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-    results = pool.map(str.strip, titles)
+    results = pool.map(str.lstrip, titles)
```

```text
['contents', 'preface ', 'index ']
```

Left stripping leaves the space after preface and index. The positions remain stable.

`1 → 2 → 3 → 4 → 5 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`from concurrent.futures import ThreadPoolExecutor`|Import a thread pool.|
|2|`titles = [" contents", "preface ", " index "]`|Pad different sides.|
|3|`with ThreadPoolExecutor(max_workers=2) as pool:`|Limit the pool to two workers.|
|4|`results = pool.map(str.lstrip, titles)`|Left stripping leaves the space after preface and index. The positions remain stable.|
|5|`print(list(results))`|Consume the ordered results.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `ThreadPoolExecutor`　Run submitted functions in a pool of threads. [↗ 086](086%20Collecting%20results%20from%20a%20thread%20pool.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `map`　Apply a callable across inputs and iterate results in input order. [↗ 086](086%20Collecting%20results%20from%20a%20thread%20pool.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `lstrip`　Strip characters only at the beginning. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

After swapping a pool worker, check whitespace at both ends and result order.

[Workshop](../appendix/studio.md) · 068 Do submissions predict finish order?

---

[简体中文](../../book/086%20%E7%BA%BF%E7%A8%8B%E6%B1%A0%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BB%93%E6%9E%9C.md) · [Contents](../SUMMARY.md) · [← 085](085%20Who%20is%20waiting%20for%20whom.md) · [087 →](087%20Process%20boundaries%20and%20the%20GIL.md)

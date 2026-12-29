[简体中文](../../book/064%20%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%88%AB%E5%90%8D.md) · [Contents](../SUMMARY.md) · [← 063](063%20Validating%20an%20unknown%20page%20count.md) · [065 →](065%20Following%20a%20package%20path%20to%20a%20submodule.md)

Part 10 · Modules, entry points and configuration · 64 / 158

# 064　Which name does import introduce?

Before you start · [005 Tracing a tool back to its import](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

> When reading across files, trace imports separately from the calls that run the application.

```mermaid
flowchart LR
    N0["Find entry point"] --> N1["Resolve imports"] --> N2["Prepare modules"] --> N3["Merge settings"] --> N4["Run main flow"]
```

One statistic is reached through a module and another through a local name. Trace both imports. Importing a module and importing a function create different local bindings. Inspect both the import statement and the later attribute lookup.

## Predict the output

[Source](../examples/064.py) · [Replay guide](../visualizations/README.md)

```python
import statistics as stats
from statistics import median
times = [1, 2, 30]
print(stats.mean(times), median(times))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import statistics as stats`|Bind the statistics module as stats.|
|2|`from statistics import median`|Import one function directly.|
|3|`times = [1, 2, 30]`|Include an unusually large delay.|
|4|`print(stats.mean(times), median(times))`|Compare the mean and median.|

**Output**

```text
11 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `median`　Middle value after sorting, averaging the middle pair for even numeric samples. [↗ 064](064%20Which%20name%20does%20import%20introduce.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `mean`　Arithmetic average. [↗ 064](064%20Which%20name%20does%20import%20introduce.md)

## Why it works

An alias changes the local spelling. It does not change the module's operations. An outlier pulls the mean away from the middle value.

## What changes in this version?

Will the two median calls differ?　[Exercise](../exercises/064.py)

```python
import statistics as stats
from statistics import median
times = [1, 2, 30]
print(stats.median(times), median(times))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-print(stats.mean(times), median(times))
+print(stats.median(times), median(times))
```

```text
2 2
```

Both resolve to the same function with the same input and return two.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`import statistics as stats`|Bind the statistics module as stats.|
|2|`from statistics import median`|Import one function directly.|
|3|`times = [1, 2, 30]`|Include an unusually large delay.|
|4|`print(stats.median(times), median(times))`|Both resolve to the same function with the same input and return two.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `median`　Middle value after sorting, averaging the middle pair for even numeric samples. [↗ 064](064%20Which%20name%20does%20import%20introduce.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

Add one slow request and compare mean with median.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/064%20%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%88%AB%E5%90%8D.md) · [Contents](../SUMMARY.md) · [← 063](063%20Validating%20an%20unknown%20page%20count.md) · [065 →](065%20Following%20a%20package%20path%20to%20a%20submodule.md)

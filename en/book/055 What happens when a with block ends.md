[简体中文](../../book/055%20with%20%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AE%A1%E7%90%86%E5%99%A8.md) · [Contents](../SUMMARY.md) · [← 054](054%20How%20a%20decorator%20with%20arguments%20is%20built.md) · [056 →](056%20The%20special%20methods%20behind%20len%20and%20if.md)

Part 8 · Iteration, wrappers and resources · 55 / 158

# 055　What happens when a with block ends?

Before you start · [028 Who releases resources when a read fails?](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [051 Where does execution resume after yield?](051%20Where%20does%20execution%20resume%20after%20yield.md)

A return sits inside a resource block. Will it bypass the closing message? A with statement asks a context manager to enter a managed region and arrange its exit. The name after as receives the value supplied on entry.

## Predict the output

[Source](../examples/055.py) · [Replay guide](../visualizations/README.md)

```python
from contextlib import contextmanager
@contextmanager
def session():
    print("open")
    try:
        yield "sources"
    finally:
        print("close")
def read():
    with session() as data:
        return data
print(read())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from contextlib import contextmanager`|Load the generator adapter.|
|2|`@contextmanager`|Build a context manager.|
|3|`def session():`|Define a session.|
|4|`print("open")`|Announce entry.|
|5|`try:`|Protect the managed interval.|
|6|`yield "sources"`|Supply the bound value.|
|7|`finally:`|Arrange cleanup.|
|8|`print("close")`|Announce exit.|
|9|`def read():`|Define the consumer.|
|10|`with session() as data:`|Enter and bind data.|
|11|`return data`|Prepare a return, then exit the block.|
|12|`print(read())`|Print after cleanup.|

**Output**

```text
open
close
sources
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 2 → 3 → 9 → 12 → 10 → 4 → 5 → 6 → 11 → 10 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `contextmanager`　Turn a generator yielding once into a context manager. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `yield`　Suspend a generator and deliver a value. [↗ 051](051%20Where%20does%20execution%20resume%20after%20yield.md)
- `finally`　Run cleanup as control leaves the protected construct. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

## Why it works

The context manager enters by advancing to yield. Leaving with resumes the generator for cleanup before the caller receives the result.

## What changes in this version?

What changes if read prints instead of returning?　[Exercise](../exercises/055.py)

```python
from contextlib import contextmanager
@contextmanager
def session():
    print("open")
    try:
        yield "sources"
    finally:
        print("close")
def read():
    with session() as data:
        print(data)
print(read())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -11 +11 @@
-        return data
+        print(data)
```

```text
open
sources
close
None
```

The data appears inside the block before close. The outer print then receives None.

`1 → 2 → 3 → 2 → 3 → 9 → 12 → 10 → 4 → 5 → 6 → 11 → 10 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`from contextlib import contextmanager`|Load the generator adapter.|
|2|`@contextmanager`|Build a context manager.|
|3|`def session():`|Define a session.|
|4|`print("open")`|Announce entry.|
|5|`try:`|Protect the managed interval.|
|6|`yield "sources"`|Supply the bound value.|
|7|`finally:`|Arrange cleanup.|
|8|`print("close")`|Announce exit.|
|9|`def read():`|Define the consumer.|
|10|`with session() as data:`|Enter and bind data.|
|11|`print(data)`|The data appears inside the block before close. The outer print then receives None.|
|12|`print(read())`|Print after cleanup.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `contextmanager`　Turn a generator yielding once into a context manager. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `yield`　Suspend a generator and deliver a value. [↗ 051](051%20Where%20does%20execution%20resume%20after%20yield.md)
- `finally`　Run cleanup as control leaves the protected construct. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

Can the next step use the result after cleanup? Printing alone does not return it.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/055%20with%20%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AE%A1%E7%90%86%E5%99%A8.md) · [Contents](../SUMMARY.md) · [← 054](054%20How%20a%20decorator%20with%20arguments%20is%20built.md) · [056 →](056%20The%20special%20methods%20behind%20len%20and%20if.md)

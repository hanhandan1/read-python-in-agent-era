[简体中文](../../book/051%20%E7%94%9F%E6%88%90%E5%99%A8%E4%B8%8E%20yield.md) · [Contents](../SUMMARY.md) · [← 050](050%20How%20for%20uses%20iter%20and%20next.md) · [052 →](052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md)

Part 8 · Iteration, wrappers and resources · 51 / 158

# 051　Where does execution resume after yield?

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md) · [050 How for uses iter() and next()](050%20How%20for%20uses%20iter%20and%20next.md)

A generator function contains several print calls. Which one runs at construction time? A generator pauses at yield rather than discarding its frame. The next request continues from the suspended position. Requesting another value after completion signals exhaustion.

## Predict the output

[Source](../examples/051.py) · [Replay guide](../visualizations/README.md)

```python
def fragments():
    print("open")
    yield "top"
    print("resume")
    yield "bottom"
stream = fragments()
print("ready")
print(next(stream))
print(next(stream))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def fragments():`|Define a generator.|
|2|`print("open")`|Announce the first advance.|
|3|`yield "top"`|Suspend with the first fragment.|
|4|`print("resume")`|Resume after the first yield.|
|5|`yield "bottom"`|Suspend again.|
|6|`stream = fragments()`|Construct without running the body.|
|7|`print("ready")`|Announce readiness.|
|8|`print(next(stream))`|Request the first value.|
|9|`print(next(stream))`|Request the second value.|

**Output**

```text
ready
open
top
resume
bottom
```

<details><summary>Main-thread line events</summary>

`1 → 6 → 7 → 8 → 2 → 3 → 9 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `yield`　Suspend a generator and deliver a value. [↗ 051](051%20Where%20does%20execution%20resume%20after%20yield.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `next`　Advance an iterator or supply an exhaustion default. [↗ 050](050%20How%20for%20uses%20iter%20and%20next.md)

## Why it works

Calling the generator function creates a suspended iterator. next starts or resumes its frame. yield hands back one value while retaining the position.

## What changes in this version?

Why do both internal messages precede the list?　[Exercise](../exercises/051.py)

```python
def fragments():
    print("open")
    yield "top"
    print("resume")
    yield "bottom"
stream = fragments()
print("ready")
print(list(stream))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -8,2 +8 @@
-print(next(stream))
-print(next(stream))
+print(list(stream))
```

```text
ready
open
resume
['top', 'bottom']
```

list exhausts the generator before the outer print runs. The two yielded values are displayed together.

`1 → 6 → 7 → 8 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`def fragments():`|Define a generator.|
|2|`print("open")`|Announce the first advance.|
|3|`yield "top"`|Suspend with the first fragment.|
|4|`print("resume")`|Resume after the first yield.|
|5|`yield "bottom"`|Suspend again.|
|6|`stream = fragments()`|Construct without running the body.|
|7|`print("ready")`|Announce readiness.|
|8|`print(list(stream))`|Exhaust the generator before printing the collected list.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `yield`　Suspend a generator and deliver a value. [↗ 051](051%20Where%20does%20execution%20resume%20after%20yield.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)

</details>

## Independent review

Compare when generator effects occur during stepping and full collection.

[Workshop](../appendix/studio.md) · 050 Where does the generator resume?

---

[简体中文](../../book/051%20%E7%94%9F%E6%88%90%E5%99%A8%E4%B8%8E%20yield.md) · [Contents](../SUMMARY.md) · [← 050](050%20How%20for%20uses%20iter%20and%20next.md) · [052 →](052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md)

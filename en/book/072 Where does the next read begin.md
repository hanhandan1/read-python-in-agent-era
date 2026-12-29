[简体中文](../../book/072%20%E6%96%87%E6%9C%AC%E7%BC%96%E7%A0%81%E4%B8%8E%E8%AF%BB%E5%8F%96%E4%BD%8D%E7%BD%AE.md) · [Contents](../SUMMARY.md) · [← 071](071%20Reading%20path%20components%20with%20pathlib.md) · [073 →](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

Part 11 · Files, text and the standard library · 72 / 158

# 072　Where does the next read() begin?

Before you start · [028 Who releases resources when a read fails?](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [071 Reading path components with pathlib](071%20Reading%20path%20components%20with%20pathlib.md)

A byte stream contains two symbols followed by AI. Predict what a text reader consumes. A byte sequence and a decoded string measure different units. A logical text position can advance by one character while the decoder consumes several bytes.

## Predict the output

[Source](../examples/072.py) · [Replay guide](../visualizations/README.md)

```python
from io import BytesIO, TextIOWrapper
raw = "π€AI".encode("utf-8")
print(len(raw))
with TextIOWrapper(BytesIO(raw), encoding="utf-8") as file:
    print(file.read(2))
    print(file.read())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from io import BytesIO, TextIOWrapper`|Load binary and text stream classes.|
|2|`raw = "π€AI".encode("utf-8")`|Encode four characters as seven bytes.|
|3|`print(len(raw))`|Measure the byte length.|
|4|`with TextIOWrapper(BytesIO(raw), encoding="utf-8") as file:`|Layer a decoder over memory.|
|5|`print(file.read(2))`|Request two characters.|
|6|`print(file.read())`|Read the remaining text.|

**Output**

```text
7
π€
AI
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `BytesIO`　A binary stream in memory. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `TextIOWrapper`　Wrap a binary stream in a text codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

UTF-8 uses two bytes for pi and three for the euro sign. The wrapper decodes before exposing characters. A second read resumes from the logical text position.

## What changes in this version?

Which character moves into the second read?　[Exercise](../exercises/072.py)

```python
from io import BytesIO, TextIOWrapper
raw = "π€AI".encode("utf-8")
print(len(raw))
with TextIOWrapper(BytesIO(raw), encoding="utf-8") as file:
    print(file.read(1))
    print(file.read())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-    print(file.read(2))
+    print(file.read(1))
```

```text
7
π
€AI
```

Reading one character consumes only pi. The euro sign and AI remain together.

`1 → 2 → 3 → 4 → 5 → 6 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`from io import BytesIO, TextIOWrapper`|Load binary and text stream classes.|
|2|`raw = "π€AI".encode("utf-8")`|Encode four characters as seven bytes.|
|3|`print(len(raw))`|Measure the byte length.|
|4|`with TextIOWrapper(BytesIO(raw), encoding="utf-8") as file:`|Layer a decoder over memory.|
|5|`print(file.read(1))`|Reading one character consumes only pi. The euro sign and AI remain together.|
|6|`print(file.read())`|Read the remaining text.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `BytesIO`　A binary stream in memory. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `TextIOWrapper`　Wrap a binary stream in a text codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Read a header and parse the body. Check the cursor did not skip a character.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/072%20%E6%96%87%E6%9C%AC%E7%BC%96%E7%A0%81%E4%B8%8E%E8%AF%BB%E5%8F%96%E4%BD%8D%E7%BD%AE.md) · [Contents](../SUMMARY.md) · [← 071](071%20Reading%20path%20components%20with%20pathlib.md) · [073 →](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

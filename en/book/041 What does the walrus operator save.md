[简体中文](../../book/041%20%E6%B5%B7%E8%B1%A1%E8%BF%90%E7%AE%97%E7%AC%A6.md) · [Contents](../SUMMARY.md) · [← 040](040%20The%20key%20function%20behind%20a%20sort.md) · [042 →](042%20Matching%20the%20shape%20of%20a%20message.md)

Part 6 · Unpacking compact expressions · 41 / 158

# 041　What does the walrus operator save?

Before you start · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [028 Who releases resources when a read fails?](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

A stream includes a blank line before its last entry. Can the loop tell it from the end? The colon-equals operator both assigns and produces a value. The surrounding parentheses make clear whether a name receives the line itself or a later comparison.

## Predict the output

[Source](../examples/041.py) · [Replay guide](../visualizations/README.md)

```python
from io import StringIO
stream = StringIO("A\n\nB\n")
while (line := stream.readline()):
    print(repr(line))
stream.close()
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from io import StringIO`|Use a text stream.|
|2|`stream = StringIO("A\n\nB\n")`|Place a blank between two entries.|
|3|`while (line := stream.readline()):`|Read once, bind and test.|
|4|`print(repr(line))`|Reveal line endings.|
|5|`stream.close()`|Close the stream.|

**Output**

```text
'A\n'
'\n'
'B\n'
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 3 → 4 → 3 → 4 → 3 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `:=`　Bind a name and yield the assigned value in an expression. [↗ 041](041%20What%20does%20the%20walrus%20operator%20save.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `readline`　Read through the next newline or return empty at end of stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `close`　Release a stream's resources. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

## Why it works

The walrus binds the returned line and tests that same value. A newline alone is truthy. End of stream yields an empty string.

## What changes in this version?

What happens if trimming comes before the test?　[Exercise](../exercises/041.py)

```python
from io import StringIO
stream = StringIO("A\n\nB\n")
while (line := stream.readline().strip()):
    print(repr(line))
stream.close()
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-while (line := stream.readline()):
+while (line := stream.readline().strip()):
```

```text
'A'
```

The blank line becomes empty, ending the loop before B. Trim after testing for end of stream.

`1 → 2 → 3 → 4 → 3 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`from io import StringIO`|Use a text stream.|
|2|`stream = StringIO("A\n\nB\n")`|Place a blank between two entries.|
|3|`while (line := stream.readline().strip()):`|The blank line becomes empty, ending the loop before B. Trim after testing for end of stream.|
|4|`print(repr(line))`|Reveal line endings.|
|5|`stream.close()`|Close the stream.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `:=`　Bind a name and yield the assigned value in an expression. [↗ 041](041%20What%20does%20the%20walrus%20operator%20save.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `readline`　Read through the next newline or return empty at end of stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `close`　Release a stream's resources. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

</details>

## Independent review

Place a blank line inside the input. Stripping can make that line indistinguishable from EOF.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/041%20%E6%B5%B7%E8%B1%A1%E8%BF%90%E7%AE%97%E7%AC%A6.md) · [Contents](../SUMMARY.md) · [← 040](040%20The%20key%20function%20behind%20a%20sort.md) · [042 →](042%20Matching%20the%20shape%20of%20a%20message.md)

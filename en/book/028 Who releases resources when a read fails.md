[简体中文](../../book/028%20finally%20%E4%B8%8E%E8%B5%84%E6%BA%90%E9%87%8A%E6%94%BE.md) · [Contents](../SUMMARY.md) · [← 027](027%20How%20exceptions%20change%20control%20flow.md) · [029 →](029%20When%20does%20a%20function%20run.md)

Part 4 · Conditions, loops and exceptions · 28 / 158

# 028　Who releases resources when a read fails?

Before you start · [027 How exceptions change control flow](027%20How%20exceptions%20change%20control%20flow.md)

A read can fail after acquiring a resource. Which statement still runs on the way out? A stream remembers where reading will continue. An in-memory stream lets us practice resource management without creating or deleting a file.

## Predict the output

[Source](../examples/028.py) · [Replay guide](../visualizations/README.md)

```python
from io import StringIO
stream = StringIO("unknown")
try:
    value = int(stream.read())
except ValueError:
    print("invalid format")
else:
    print(value)
finally:
    stream.close()
print(stream.closed)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from io import StringIO`|Import an in-memory text stream.|
|2|`stream = StringIO("unknown")`|Fill it with invalid digits.|
|3|`try:`|Begin the protected section.|
|4|`value = int(stream.read())`|Read the remaining text and convert it.|
|5|`except ValueError:`|Recognize a conversion failure.|
|6|`print("invalid format")`|Report invalid input.|
|7|`else:`|Select the successful path.|
|8|`print(value)`|Show the parsed value.|
|9|`finally:`|Enter unconditional cleanup.|
|10|`stream.close()`|Release the stream.|
|11|`print(stream.closed)`|Check the closed flag.|

**Output**

```text
invalid format
True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 10 → 11`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `finally`　Run cleanup as control leaves the protected construct. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `close`　Release a stream's resources. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `closed`　Inspect whether the stream is closed. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

## Why it works

finally handles cleanup on ordinary completion and exceptional exits. Closing a stream is independent of whether parsing succeeded.

## What changes in this version?

Is the stream also closed after a valid read?　[Exercise](../exercises/028.py)

```python
from io import StringIO
stream = StringIO("42")
try:
    value = int(stream.read())
except ValueError:
    print("invalid format")
else:
    print(value)
finally:
    stream.close()
print(stream.closed)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-stream = StringIO("unknown")
+stream = StringIO("42")
```

```text
42
True
```

The success branch prints 42 before cleanup. closed is True in both runs.

`1 → 2 → 3 → 4 → 8 → 10 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`from io import StringIO`|Import an in-memory text stream.|
|2|`stream = StringIO("42")`|The success branch prints 42 before cleanup. closed is True in both runs.|
|3|`try:`|Begin the protected section.|
|4|`value = int(stream.read())`|Read the remaining text and convert it.|
|5|`except ValueError:`|Recognize a conversion failure.|
|6|`print("invalid format")`|Report invalid input.|
|7|`else:`|Select the successful path.|
|8|`print(value)`|Show the parsed value.|
|9|`finally:`|Enter unconditional cleanup.|
|10|`stream.close()`|Release the stream.|
|11|`print(stream.closed)`|Check the closed flag.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `finally`　Run cleanup as control leaves the protected construct. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `close`　Release a stream's resources. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `closed`　Inspect whether the stream is closed. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

</details>

## Part review

Do continue and break skip the same records?

<details><summary>Suggested approach</summary>

continue skips the rest of one iteration. break exits the closest loop. Put a good record after a bad one to see which survives.

</details>

## Independent review

Force a conversion failure and inspect closed. Cleanup must cover failure paths too.

[Workshop](../appendix/studio.md) · 032 Who performs cleanup after failure?

---

[简体中文](../../book/028%20finally%20%E4%B8%8E%E8%B5%84%E6%BA%90%E9%87%8A%E6%94%BE.md) · [Contents](../SUMMARY.md) · [← 027](027%20How%20exceptions%20change%20control%20flow.md) · [029 →](029%20When%20does%20a%20function%20run.md)

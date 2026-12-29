[简体中文](../../book/075%20%E6%97%A5%E5%BF%97%E7%BA%A7%E5%88%AB%E4%B8%8E%E8%BF%87%E6%BB%A4.md) · [Contents](../SUMMARY.md) · [← 074](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md) · [076 →](076%20One%20instant%20two%20calendar%20dates.md)

Part 11 · Files, text and the standard library · 75 / 158

# 075　Why is the log message missing?

Before you start · [028 Who releases resources when a read fails?](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

A logger accepts an event and yet the destination stays silent. Trace both thresholds. Logging has two decision points here. The logger determines whether an event qualifies and the handler determines whether a particular destination receives it.

## Predict the output

[Source](../examples/075.py) · [Replay guide](../visualizations/README.md)

```python
import logging
from io import StringIO
out = StringIO()
log = logging.Logger("reader", level=logging.INFO)
sink = logging.StreamHandler(out)
sink.setLevel(logging.WARNING)
sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
log.addHandler(sink)
log.info("start")
log.warning("missing page number")
print(out.getvalue().strip())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import logging`|Load logging.|
|2|`from io import StringIO`|Use a text buffer.|
|3|`out = StringIO()`|Capture output in memory.|
|4|`log = logging.Logger("reader", level=logging.INFO)`|Set the logger threshold.|
|5|`sink = logging.StreamHandler(out)`|Connect a stream handler.|
|6|`sink.setLevel(logging.WARNING)`|Allow warnings and above.|
|7|`sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))`|Choose level and message fields.|
|8|`log.addHandler(sink)`|Attach the configured handler.|
|9|`log.info("start")`|Submit an informational event.|
|10|`log.warning("missing page number")`|Submit a warning.|
|11|`print(out.getvalue().strip())`|Read captured text.|

**Output**

```text
WARNING missing page number
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Logger`　Create and route log records. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `INFO`　Severity for routine progress. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `StreamHandler`　Write log records to a stream. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `setLevel`　Set a minimum severity threshold. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `WARNING`　Severity for a condition worth attention. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `setFormatter`　Attach a formatter to a handler. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `Formatter`　Describe how a log record becomes text. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `addHandler`　Attach a handler to a logger. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `info`　Submit a routine event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `warning`　Submit a warning event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `getvalue`　Read the contents of an in-memory buffer. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

## Why it works

The logger first decides whether to create a record. Each attached handler can filter again. Lowering a handler cannot recover messages already rejected upstream.

## What changes in this version?

Will DEBUG on the handler reveal the start message?　[Exercise](../exercises/075.py)

```python
import logging
from io import StringIO
out = StringIO()
log = logging.Logger("reader", level=logging.INFO)
sink = logging.StreamHandler(out)
sink.setLevel(logging.DEBUG)
sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
log.addHandler(sink)
log.info("start")
log.warning("missing page number")
print(out.getvalue().strip())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-sink.setLevel(logging.WARNING)
+sink.setLevel(logging.DEBUG)
```

```text
INFO start
WARNING missing page number
```

Yes. The INFO logger permits it and the handler now does too. A DEBUG message would still fail upstream.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11`

|Line|Source|What happens|
|---:|---|---|
|1|`import logging`|Load logging.|
|2|`from io import StringIO`|Use a text buffer.|
|3|`out = StringIO()`|Capture output in memory.|
|4|`log = logging.Logger("reader", level=logging.INFO)`|Set the logger threshold.|
|5|`sink = logging.StreamHandler(out)`|Connect a stream handler.|
|6|`sink.setLevel(logging.DEBUG)`|Yes. The INFO logger permits it and the handler now does too. A DEBUG message would still fail upstream.|
|7|`sink.setFormatter(logging.Formatter("%(levelname)s %(message)s"))`|Choose level and message fields.|
|8|`log.addHandler(sink)`|Attach the configured handler.|
|9|`log.info("start")`|Submit an informational event.|
|10|`log.warning("missing page number")`|Submit a warning.|
|11|`print(out.getvalue().strip())`|Read captured text.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `StringIO`　A text stream backed by memory. [↗ 028](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Logger`　Create and route log records. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `INFO`　Severity for routine progress. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `StreamHandler`　Write log records to a stream. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `setLevel`　Set a minimum severity threshold. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `DEBUG`　Severity for detailed diagnostic events. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `setFormatter`　Attach a formatter to a handler. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `Formatter`　Describe how a log record becomes text. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `addHandler`　Attach a handler to a logger. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `info`　Submit a routine event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `warning`　Submit a warning event. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `getvalue`　Read the contents of an in-memory buffer. [↗ 075](075%20Why%20is%20the%20log%20message%20missing.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

</details>

## Independent review

For missing debug logs, inspect both logger and handler thresholds.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/075%20%E6%97%A5%E5%BF%97%E7%BA%A7%E5%88%AB%E4%B8%8E%E8%BF%87%E6%BB%A4.md) · [Contents](../SUMMARY.md) · [← 074](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md) · [076 →](076%20One%20instant%20two%20calendar%20dates.md)

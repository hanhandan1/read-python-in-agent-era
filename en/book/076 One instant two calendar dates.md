[简体中文](../../book/076%20%E6%97%A5%E6%9C%9F%E4%B8%8E%E6%97%B6%E5%8C%BA%E8%BD%AC%E6%8D%A2.md) · [Contents](../SUMMARY.md) · [← 075](075%20Why%20is%20the%20log%20message%20missing.md) · [077 →](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

Part 11 · Files, text and the standard library · 76 / 158

# 076　One instant, two calendar dates

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md) · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

A UTC timestamp and a local timestamp show different dates. Can they refer to one instant? A timestamp with an offset identifies an instant and a way to read the clock. The local calendar date can change at midnight while the instant remains fixed.

## Predict the output

[Source](../examples/076.py) · [Replay guide](../visualizations/README.md)

```python
from datetime import datetime, timedelta, timezone
start = datetime(2026, 1, 1, 18, 0, tzinfo=timezone.utc)
zone = timezone(timedelta(hours=8))
local = start.astimezone(zone)
print(local.isoformat())
print(local == start)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from datetime import datetime, timedelta, timezone`|Load timezone-aware types.|
|2|`start = datetime(2026, 1, 1, 18, 0, tzinfo=timezone.utc)`|Specify an instant in UTC.|
|3|`zone = timezone(timedelta(hours=8))`|Create a fixed offset.|
|4|`local = start.astimezone(zone)`|Convert the instant.|
|5|`print(local.isoformat())`|Display date, time and offset.|
|6|`print(local == start)`|Compare the instants.|

**Output**

```text
2026-01-02T02:00:00+08:00
True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `datetime`　Represent a calendar date and time with optional timezone information. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `timedelta`　Represent a duration. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `timezone`　Represent a fixed offset from UTC. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `astimezone`　Convert a timestamp to another zone while preserving the instant. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `isoformat`　Produce a standardized date or time string. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

Conversion adds the offset to the displayed clock while preserving the instant. Replacing timezone metadata keeps the clock reading and changes the instant.

## What changes in this version?

Does relabeling move the date forward?　[Exercise](../exercises/076.py)

```python
from datetime import datetime, timedelta, timezone
start = datetime(2026, 1, 1, 18, 0, tzinfo=timezone.utc)
zone = timezone(timedelta(hours=8))
local = start.replace(tzinfo=zone)
print(local.isoformat())
print(local == start)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-local = start.astimezone(zone)
+local = start.replace(tzinfo=zone)
```

```text
2026-01-01T18:00:00+08:00
False
```

No. The clock still says eighteen but now at UTC plus eight, so equality fails.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from datetime import datetime, timedelta, timezone`|Load timezone-aware types.|
|2|`start = datetime(2026, 1, 1, 18, 0, tzinfo=timezone.utc)`|Specify an instant in UTC.|
|3|`zone = timezone(timedelta(hours=8))`|Create a fixed offset.|
|4|`local = start.replace(tzinfo=zone)`|No. The clock still says eighteen but now at UTC plus eight, so equality fails.|
|5|`print(local.isoformat())`|Display date, time and offset.|
|6|`print(local == start)`|Compare the instants.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `datetime`　Represent a calendar date and time with optional timezone information. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `timedelta`　Represent a duration. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `timezone`　Represent a fixed offset from UTC. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `replace`　Return a copy with matching substrings replaced. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `isoformat`　Produce a standardized date or time string. [↗ 076](076%20One%20instant%20two%20calendar%20dates.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Compare timestamps after a timezone change. Relabeling can alter the instant.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/076%20%E6%97%A5%E6%9C%9F%E4%B8%8E%E6%97%B6%E5%8C%BA%E8%BD%AC%E6%8D%A2.md) · [Contents](../SUMMARY.md) · [← 075](075%20Why%20is%20the%20log%20message%20missing.md) · [077 →](077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

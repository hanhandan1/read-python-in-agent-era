[简体中文](../../book/010%20%E8%BD%AC%E4%B9%89%E5%AD%97%E7%AC%A6%E4%B8%8E%20repr.md) · [Contents](../SUMMARY.md) · [← 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md) · [011 →](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)

Part 2 · Values, types and truth · 10 / 158

# 010　How many lines are in the log?

Before you start · [004 Why does typing 3 give us 33?](004%20Why%20does%20typing%203%20give%20us%2033.md)

A log entry can occupy two screen lines. Inspect the value before counting records. An escape sequence uses a backslash to give the following character a special meaning. The raw prefix changes how the literal is parsed before print ever receives it.

## Predict the output

[Source](../examples/010.py) · [Replay guide](../visualizations/README.md)

```python
message = "question\nanswer"
print(message)
print(repr(message))
print(len(message))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`message = "question\nanswer"`|Build a string with a line break.|
|2|`print(message)`|Render its contents.|
|3|`print(repr(message))`|Show the escaped representation.|
|4|`print(len(message))`|Count Unicode code points in the original.|

**Output**

```text
question
answer
'question\nanswer'
15
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

The normal string parser turns backslash-n into a single newline. repr makes that invisible character visible. Display quotes belong to the representation.

## What changes in this version?

How does a raw string change the length?　[Exercise](../exercises/010.py)

```python
message = r"question\nanswer"
print(message)
print(repr(message))
print(len(message))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-message = "question\nanswer"
+message = r"question\nanswer"
```

```text
question\nanswer
'question\\nanswer'
16
```

The slash and n survive as two characters, so the value grows by one and prints on one line.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`message = r"question\nanswer"`|The slash and n survive as two characters, so the value grows by one and prints on one line.|
|2|`print(message)`|Render its contents.|
|3|`print(repr(message))`|Show the escaped representation.|
|4|`print(len(message))`|Count Unicode code points in the original.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `escapes`　A backslash can introduce a special character in a string literal. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Count actual line breaks in a log. Use repr to distinguish a literal backslash from a newline.

[Workshop](../appendix/studio.md) · 022 How long is a newline?

---

[简体中文](../../book/010%20%E8%BD%AC%E4%B9%89%E5%AD%97%E7%AC%A6%E4%B8%8E%20repr.md) · [Contents](../SUMMARY.md) · [← 009](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md) · [011 →](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)

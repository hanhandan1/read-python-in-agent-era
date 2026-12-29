[简体中文](../../book/002%20%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E4%B8%8E%E5%AE%9E%E5%8F%82.md) · [Contents](../SUMMARY.md) · [← 001](001%20Who%20reads%20the%20first%20line%20of%20code.md) · [003 →](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

Part 1 · From a script to its first output · 2 / 158

# 002　Reading a call from its parentheses

Before you start · [001 Who reads the first line of code?](001%20Who%20reads%20the%20first%20line%20of%20code.md)

A progress report has three pieces and a second message. Predict where the line break will fall. Read from the callable name to the matching closing parenthesis. Commas separate arguments. The quoted middle dot belongs to the separator string, while the spaces around it also count as output.

## Predict the output

[Source](../examples/002.py) · [Replay guide](../visualizations/README.md)

```python
print("retrieve", 2, "items", sep=" · ", end=" → ")
print("awaiting confirmation")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`print("retrieve", 2, "items", sep=" · ", end=" → ")`|Insert sep between values and end after the last one.|
|2|`print("awaiting confirmation")`|Use the default newline after the confirmation.|

**Output**

```text
retrieve · 2 · items → awaiting confirmation
```

<details><summary>Main-thread line events</summary>

`1 → 2`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sep`　Text inserted between print arguments. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `end`　Text appended after the last print argument. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

Positional arguments supply the pieces. Keyword arguments control the gaps and ending. Both calls write to the same stream.

## What changes in this version?

Does a period start a new line?　[Exercise](../exercises/002.py)

```python
print("retrieve", 2, "items", sep=" · ", end=".")
print("awaiting confirmation")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-print("retrieve", 2, "items", sep=" · ", end=" → ")
+print("retrieve", 2, "items", sep=" · ", end=".")
```

```text
retrieve · 2 · items.awaiting confirmation
```

No. The period replaces the arrow and its spaces. The next message follows immediately.

`1 → 2`

|Line|Source|What happens|
|---:|---|---|
|1|`print("retrieve", 2, "items", sep=" · ", end=".")`|No. The period replaces the arrow and its spaces. The next message follows immediately.|
|2|`print("awaiting confirmation")`|Use the default newline after the confirmation.|

- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `sep`　Text inserted between print arguments. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `end`　Text appended after the last print argument. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Inspect separators and line endings. Would a consumer know where the first message ends?

[Workshop](../appendix/studio.md) · 018 How does argument order shape the output?

---

[简体中文](../../book/002%20%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E4%B8%8E%E5%AE%9E%E5%8F%82.md) · [Contents](../SUMMARY.md) · [← 001](001%20Who%20reads%20the%20first%20line%20of%20code.md) · [003 →](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

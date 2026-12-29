[简体中文](../../book/001%20%E6%BA%90%E7%A0%81%E3%80%81%E8%A7%A3%E9%87%8A%E5%99%A8%E4%B8%8E%20print%20%E8%BE%93%E5%87%BA.md) · [Contents](../SUMMARY.md) · [002 →](002%20Reading%20a%20call%20from%20its%20parentheses.md)

Part 1 · From a script to its first output · 1 / 158

# 001　Who reads the first line of code?

> Look for the action first. A string can explain the code or supply input to a function.

```mermaid
flowchart LR
    N0["Source"] --> N1["Interpreter"] --> N2["Code object"] --> N3["Entry point"] --> N4["Terminal output"]
```

Open the .py file an agent sent you. The text you see is source code. Python's interpreter runs it. Both lines contain messages in quotes. How many reach the terminal? A function is a named operation. In a script, writing a value and asking a function to display it are separate actions. A comment beginning with # is another way to leave a note for a reader.

## Predict the output

[Source](../examples/001.py) · [Replay guide](../visualizations/README.md)

```python
"Question received"
print("Searching sources")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`"Question received"`|Quotes delimit the module docstring.|
|2|`print("Searching sources")`|Parentheses call the built-in print function with one string.|

**Output**

```text
Searching sources
```

<details><summary>Main-thread line events</summary>

`1 → 2`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

A string at the start can document the script. In a shell an expression may echo automatically. A script needs an output operation. Even a convincing status message proves nothing about a search.

## What changes in this version?

Which message appears first? Has the search happened?　[Exercise](../exercises/001.py)

```python
print("Question received")
print("Searching sources")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-"Question received"
+print("Question received")
```

```text
Question received
Searching sources
```

The first call now reports receipt. The second announces a search. Neither calls a search tool.

`1 → 2`

|Line|Source|What happens|
|---:|---|---|
|1|`print("Question received")`|The first call now reports receipt. The second announces a search. Neither calls a search tool.|
|2|`print("Searching sources")`|Parentheses call the built-in print function with one string.|

- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

A tool claims success. Find the call that actually emits the log. Would a bare string in a script do that?

[Workshop](../appendix/studio.md) · 017 When does text reach the screen?

---

[简体中文](../../book/001%20%E6%BA%90%E7%A0%81%E3%80%81%E8%A7%A3%E9%87%8A%E5%99%A8%E4%B8%8E%20print%20%E8%BE%93%E5%87%BA.md) · [Contents](../SUMMARY.md) · [002 →](002%20Reading%20a%20call%20from%20its%20parentheses.md)

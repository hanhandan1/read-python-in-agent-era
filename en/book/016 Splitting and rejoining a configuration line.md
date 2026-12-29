[简体中文](../../book/016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md) · [Contents](../SUMMARY.md) · [← 015](015%20Reading%20slices%20with%20two%20boundaries.md) · [017 →](017%20When%20does%20a%20list%20change%20in%20place.md)

Part 3 · Containers and shared references · 16 / 158

# 016　Splitting and rejoining a configuration line

Before you start · [015 Reading slices with two boundaries](015%20Reading%20slices%20with%20two%20boundaries.md)

A configuration line names several tools. The stored delimiter and the displayed separator need not match. Each string operation returns a result. The original string is immutable, so follow the receiving names rather than expecting the original line to change.

## Predict the output

[Source](../examples/016.py) · [Replay guide](../visualizations/README.md)

```python
raw = "  find,summarize,translate  "
clean = raw.strip()
tools = clean.split(",")
menu = " / ".join(tools)
print(tools, menu)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "  find,summarize,translate  "`|Start with padded input.|
|2|`clean = raw.strip()`|Remove outer spaces.|
|3|`tools = clean.split(",")`|Split on commas.|
|4|`menu = " / ".join(tools)`|Insert the menu separator between elements.|
|5|`print(tools, menu)`|Compare structure with presentation.|

**Output**

```text
['find', 'summarize', 'translate'] find / summarize / translate
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `split`　Divide text into a list using a delimiter or whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

strip removes surrounding whitespace. An explicit separator in split preserves empty fields. Validate those fields before using them as tool names.

## What changes in this version?

Will two adjacent commas be collapsed?　[Exercise](../exercises/016.py)

```python
raw = "  find,,summarize,translate  "
clean = raw.strip()
tools = clean.split(",")
menu = " / ".join(tools)
print(tools, menu)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-raw = "  find,summarize,translate  "
+raw = "  find,,summarize,translate  "
```

```text
['find', '', 'summarize', 'translate'] find /  / summarize / translate
```

They create an empty string. join still inserts a separator on either side of that empty field.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "  find,,summarize,translate  "`|They create an empty string. join still inserts a separator on either side of that empty field.|
|2|`clean = raw.strip()`|Remove outer spaces.|
|3|`tools = clean.split(",")`|Split on commas.|
|4|`menu = " / ".join(tools)`|Insert the menu separator between elements.|
|5|`print(tools, menu)`|Compare structure with presentation.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `split`　Divide text into a list using a delimiter or whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `join`　Insert the receiving string between text elements. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Repeated separators can encode an empty field. Decide whether to keep, reject or remove it.

[Workshop](../appendix/studio.md) · 035 What survives trimming and splitting?

---

[简体中文](../../book/016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md) · [Contents](../SUMMARY.md) · [← 015](015%20Reading%20slices%20with%20two%20boundaries.md) · [017 →](017%20When%20does%20a%20list%20change%20in%20place.md)

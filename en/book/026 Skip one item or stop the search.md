[简体中文](../../book/026%20continue%20%E4%B8%8E%20break.md) · [Contents](../SUMMARY.md) · [← 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [027 →](027%20How%20exceptions%20change%20control%20flow.md)

Part 4 · Conditions, loops and exceptions · 26 / 158

# 026　Skip one item or stop the search?

Before you start · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md) · [025 Finding the exit from a while loop](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

A search ignores empty titles and needs only two good results. Mark both exits. A blank item should not make the rest of the input invisible. Look for the closest enclosing loop whenever you encounter a jump.

## Predict the output

[Source](../examples/026.py) · [Replay guide](../visualizations/README.md)

```python
rows = ["A", "", "B", "C"]
shown = []
for title in rows:
    if not title:
        continue
    shown.append(title)
    if len(shown) == 2:
        break
print(shown)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`rows = ["A", "", "B", "C"]`|Include a blank between valid titles.|
|2|`shown = []`|Collect accepted names.|
|3|`for title in rows:`|Visit entries in order.|
|4|`if not title:`|Detect an empty string.|
|5|`continue`|Skip this iteration.|
|6|`shown.append(title)`|Retain a real title.|
|7|`if len(shown) == 2:`|Test the result count.|
|8|`break`|Stop after the second match.|
|9|`print(shown)`|Inspect the collected titles.|

**Output**

```text
['A', 'B']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 6 → 7 → 3 → 4 → 5 → 3 → 4 → 6 → 7 → 8 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `continue`　Skip the remainder of this iteration. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

continue skips the rest of this iteration. break leaves the innermost loop. Put a valid title after a blank to expose the difference.

## What changes in this version?

Which useful result is lost?　[Exercise](../exercises/026.py)

```python
rows = ["A", "", "B", "C"]
shown = []
for title in rows:
    if not title:
        break
    shown.append(title)
    if len(shown) == 2:
        break
print(shown)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-        continue
+        break
```

```text
['A']
```

Breaking at the blank prevents B from being read. Only A has reached the list.

`1 → 2 → 3 → 4 → 6 → 7 → 3 → 4 → 5 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`rows = ["A", "", "B", "C"]`|Include a blank between valid titles.|
|2|`shown = []`|Collect accepted names.|
|3|`for title in rows:`|Visit entries in order.|
|4|`if not title:`|Detect an empty string.|
|5|`break`|Breaking at the blank prevents B from being read. Only A has reached the list.|
|6|`shown.append(title)`|Retain a real title.|
|7|`if len(shown) == 2:`|Test the result count.|
|8|`break`|Stop after the second match.|
|9|`print(shown)`|Inspect the collected titles.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `break`　Exit the innermost loop immediately. [↗ 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Put one malformed record between two valid ones. Check whether the last item still runs.

[Workshop](../appendix/studio.md) · 030 Skip one item or end the search?

---

[简体中文](../../book/026%20continue%20%E4%B8%8E%20break.md) · [Contents](../SUMMARY.md) · [← 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · [027 →](027%20How%20exceptions%20change%20control%20flow.md)

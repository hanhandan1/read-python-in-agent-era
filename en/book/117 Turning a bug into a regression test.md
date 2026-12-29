[简体中文](../../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · [Contents](../SUMMARY.md) · [← 116](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md) · [118 →](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

Part 17 · Reviewing changes and testing fixes · 117 / 158

# 117　Turning a bug into a regression test

Before you start · [116 Spotting behavior changes in a Git diff](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

A rule should allow the first three attempts. Turn the exact boundary into a permanent test. A regression test preserves an example of a past defect. First make the test fail for the right reason. Then apply the smallest fix and check its neighbors.

## Predict the output

[Source](../examples/117.py) · [Replay guide](../visualizations/README.md)

```python
def allowed(attempt):
    return 1 <= attempt < 3
cases = [(2, True), (3, True), (4, False)]
failures = []
for attempt, expected in cases:
    actual = allowed(attempt)
    if actual != expected:
        failures.append((attempt, expected, actual))
print("FAIL", failures)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def allowed(attempt):`|Define the policy.|
|2|`return 1 <= attempt < 3`|Use the suspect upper bound.|
|3|`cases = [(2, True), (3, True), (4, False)]`|Supply independent expectations.|
|4|`failures = []`|Collect mismatches.|
|5|`for attempt, expected in cases:`|Visit each example.|
|6|`actual = allowed(attempt)`|Run the policy.|
|7|`if actual != expected:`|Compare with the requirement.|
|8|`failures.append((attempt, expected, actual))`|Retain the full discrepancy.|
|9|`print("FAIL", failures)`|Report failed cases.|

**Output**

```text
FAIL [(3, True, False)]
```

<details><summary>Main-thread line events</summary>

`1 → 3 → 4 → 5 → 6 → 2 → 7 → 5 → 6 → 2 → 7 → 8 → 5 → 6 → 2 → 7 → 5 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Test just below, at and just above the limit. Keep expected values independent of the implementation so a mistaken comparison cannot rewrite its own test.

## What changes in this version?

Which failure vanishes after restoring equality?　[Exercise](../exercises/117.py)

```python
def allowed(attempt):
    return 1 <= attempt <= 3
cases = [(2, True), (3, True), (4, False)]
failures = []
for attempt, expected in cases:
    actual = allowed(attempt)
    if actual != expected:
        failures.append((attempt, expected, actual))
print("FAIL", failures)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-    return 1 <= attempt < 3
+    return 1 <= attempt <= 3
```

```text
FAIL []
```

Attempt three now returns True. Two and four still behave as required. The empty failure list covers only these cases.

`1 → 3 → 4 → 5 → 6 → 2 → 7 → 5 → 6 → 2 → 7 → 5 → 6 → 2 → 7 → 5 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`def allowed(attempt):`|Define the policy.|
|2|`return 1 <= attempt <= 3`|Attempt three now returns True. Two and four still behave as required. The empty failure list covers only these cases.|
|3|`cases = [(2, True), (3, True), (4, False)]`|Supply independent expectations.|
|4|`failures = []`|Collect mismatches.|
|5|`for attempt, expected in cases:`|Visit each example.|
|6|`actual = allowed(attempt)`|Run the policy.|
|7|`if actual != expected:`|Compare with the requirement.|
|8|`failures.append((attempt, expected, actual))`|Retain the full discrepancy.|
|9|`print("FAIL", failures)`|Report failed cases.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Retain the original failure and the first input beyond the boundary.

[Workshop](../appendix/studio.md) · 112 Which test reproduces the bug?

---

[简体中文](../../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · [Contents](../SUMMARY.md) · [← 116](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md) · [118 →](118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

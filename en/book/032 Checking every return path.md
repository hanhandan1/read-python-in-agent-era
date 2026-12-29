[简体中文](../../book/032%20return%20%E4%B8%8E%E8%BF%94%E5%9B%9E%E8%B7%AF%E5%BE%84.md) · [Contents](../SUMMARY.md) · [← 031](031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md) · [033 →](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

Part 5 · From arguments to return values · 32 / 158

# 032　Checking every return path

Before you start · [024 Page numbers start at one, indexes at zero](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md) · [029 When does a function run?](029%20When%20does%20a%20function%20run.md)

Finding a title at the very first position can look like failure. Check every exit. A search can legitimately return the first index. Keep the sentinel for failure distinct from every successful value, especially in a truth test.

## Predict the output

[Source](../examples/032.py) · [Replay guide](../visualizations/README.md)

```python
def find_title(titles, target):
    for index, title in enumerate(titles):
        if title == target:
            return index
titles = ["home", "details", "home"]
result = find_title(titles, "home")
print(result, bool(result), result is not None)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def find_title(titles, target):`|Take a sequence and a target.|
|2|`for index, title in enumerate(titles):`|Track position and title together.|
|3|`if title == target:`|Test for a match.|
|4|`return index`|Return the earliest matching index.|
|5|`titles = ["home", "details", "home"]`|Include a repeated title.|
|6|`result = find_title(titles, "home")`|Search from the beginning.|
|7|`print(result, bool(result), result is not None)`|Contrast truthiness with presence.|

**Output**

```text
0 False True
```

<details><summary>Main-thread line events</summary>

`1 → 5 → 6 → 2 → 3 → 4 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `index`　Locate the first equal item or raise ValueError. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

## Why it works

return immediately unwinds the current call. Falling off the end gives None. A successful index of zero is also falsy.

## What changes in this version?

What distinguishes an absent appendix from a match at zero?　[Exercise](../exercises/032.py)

```python
def find_title(titles, target):
    for index, title in enumerate(titles):
        if title == target:
            return index
titles = ["home", "details", "home"]
result = find_title(titles, "appendix")
print(result, bool(result), result is not None)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-result = find_title(titles, "home")
+result = find_title(titles, "appendix")
```

```text
None False False
```

Both fail the truth test. Only the absent target returns None and fails the explicit presence check.

`1 → 5 → 6 → 2 → 3 → 2 → 3 → 2 → 3 → 2 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`def find_title(titles, target):`|Take a sequence and a target.|
|2|`for index, title in enumerate(titles):`|Track position and title together.|
|3|`if title == target:`|Test for a match.|
|4|`return index`|Return the earliest matching index.|
|5|`titles = ["home", "details", "home"]`|Include a repeated title.|
|6|`result = find_title(titles, "appendix")`|Both fail the truth test. Only the absent target returns None and fails the explicit presence check.|
|7|`print(result, bool(result), result is not None)`|Contrast truthiness with presence.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `index`　Locate the first equal item or raise ValueError. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

</details>

## Independent review

Force a search miss. How can the caller distinguish an implicit None from a failure?

[Workshop](../appendix/studio.md) · 047 Which path has no explicit return?

---

[简体中文](../../book/032%20return%20%E4%B8%8E%E8%BF%94%E5%9B%9E%E8%B7%AF%E5%BE%84.md) · [Contents](../SUMMARY.md) · [← 031](031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md) · [033 →](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

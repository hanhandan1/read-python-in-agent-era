[简体中文](../../book/036%20%E5%88%97%E8%A1%A8%E6%8E%A8%E5%AF%BC%E5%BC%8F.md) · [Contents](../SUMMARY.md) · [← 035](035%20Following%20recursion%20through%20the%20call%20stack.md) · [037 →](037%20Which%20records%20disappear%20in%20a%20dictionary.md)

Part 6 · Unpacking compact expressions · 36 / 158

# 036　Expanding a list comprehension into a loop

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md)

> Even a single line has an order of execution. Find the data source, the filter and the final expression.

```mermaid
flowchart LR
    N0["Iterable"] --> N1["Next item"] --> N2["Filter"] --> N3["Evaluate"] --> N4["Collect results"]
```

Expand a compact expression into a loop. Which part executes before the name lookup? A comprehension collects the value of an expression for each accepted item. Read the for clause first, then the filter and finally the expression on the left.

## Predict the output

[Source](../examples/036.py) · [Replay guide](../visualizations/README.md)

```python
users = [{"name": "Ann", "age": 18}, {"name": "Ning"}, {"name": "Sam", "age": 20}]
names = [user.get("name") for user in users if user.get("age", 0) >= 18]
expanded = []
for user in users:
    if user.get("age", 0) >= 18:
        expanded.append(user.get("name"))
print(names, expanded, names == expanded)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`users = [{"name": "Ann", "age": 18}, {"name": "Ning"}, {"name": "Sam", "age": 20}]`|Include a boundary case and a missing age.|
|2|`names = [user.get("name") for user in users if user.get("age", 0) >= 18]`|Select eligible names.|
|3|`expanded = []`|Start a comparison list.|
|4|`for user in users:`|Visit the same records.|
|5|`if user.get("age", 0) >= 18:`|Retest the original rule.|
|6|`expanded.append(user.get("name"))`|Collect each accepted name.|
|7|`print(names, expanded, names == expanded)`|Compare values and order.|

**Output**

```text
['Ann', 'Sam'] ['Ann', 'Sam'] True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 2 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 4 → 5 → 6 → 4 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

For each user, the filter runs before the expression on the left. Missing ages default to zero. The expanded loop gives us a reference implementation.

## What changes in this version?

Do the two versions still agree at eighteen?　[Exercise](../exercises/036.py)

```python
users = [{"name": "Ann", "age": 18}, {"name": "Ning"}, {"name": "Sam", "age": 20}]
names = [user.get("name") for user in users if user.get("age", 0) > 18]
expanded = []
for user in users:
    if user.get("age", 0) >= 18:
        expanded.append(user.get("name"))
print(names, expanded, names == expanded)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-names = [user.get("name") for user in users if user.get("age", 0) >= 18]
+names = [user.get("name") for user in users if user.get("age", 0) > 18]
```

```text
['Sam'] ['Ann', 'Sam'] False
```

Only the comprehension uses a strict comparison. It drops Ann while the expanded loop keeps her.

`1 → 2 → 2 → 2 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 4 → 5 → 6 → 4 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`users = [{"name": "Ann", "age": 18}, {"name": "Ning"}, {"name": "Sam", "age": 20}]`|Include a boundary case and a missing age.|
|2|`names = [user.get("name") for user in users if user.get("age", 0) > 18]`|Only the comprehension uses a strict comparison. It drops Ann while the expanded loop keeps her.|
|3|`expanded = []`|Start a comparison list.|
|4|`for user in users:`|Visit the same records.|
|5|`if user.get("age", 0) >= 18:`|Retest the original rule.|
|6|`expanded.append(user.get("name"))`|Collect each accepted name.|
|7|`print(names, expanded, names == expanded)`|Compare values and order.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `>=`　Include the lower endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Include an exact threshold hit. Values on either side alone cannot distinguish > from >=.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/036%20%E5%88%97%E8%A1%A8%E6%8E%A8%E5%AF%BC%E5%BC%8F.md) · [Contents](../SUMMARY.md) · [← 035](035%20Following%20recursion%20through%20the%20call%20stack.md) · [037 →](037%20Which%20records%20disappear%20in%20a%20dictionary.md)

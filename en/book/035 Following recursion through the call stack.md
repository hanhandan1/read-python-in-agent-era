[简体中文](../../book/035%20%E9%80%92%E5%BD%92%E4%B8%8E%E8%B0%83%E7%94%A8%E6%A0%88.md) · [Contents](../SUMMARY.md) · [← 034](034%20How%20a%20closure%20remembers%20the%20last%20call.md) · [036 →](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)

Part 5 · From arguments to return values · 35 / 158

# 035　Following recursion through the call stack

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md) · [023 Tracking a growing list of results](023%20Tracking%20a%20growing%20list%20of%20results.md)

Nested cards can hold more cards. Count leaves without assuming a fixed depth. A recursive function calls itself with a smaller part of the problem. The base case stops descending. Each suspended caller waits with its own local variables.

## Predict the output

[Source](../examples/035.py) · [Replay guide](../visualizations/README.md)

```python
def count_cards(item):
    if not isinstance(item, list):
        return 1
    total = 0
    for child in item:
        total += count_cards(child)
    return total
cards = ["entry", ["rules", ["example"]], []]
print(count_cards(cards))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def count_cards(item):`|Take one node.|
|2|`if not isinstance(item, list):`|Recognize a leaf.|
|3|`return 1`|Count it once.|
|4|`total = 0`|Start a local subtotal.|
|5|`for child in item:`|Visit each child.|
|6|`total += count_cards(child)`|Wait for its count before adding.|
|7|`return total`|Send the subtotal upward.|
|8|`cards = ["entry", ["rules", ["example"]], []]`|Build a tree with an empty branch.|
|9|`print(count_cards(cards))`|Count from the root.|

**Output**

```text
3
```

<details><summary>Main-thread line events</summary>

`1 → 8 → 9 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 6 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 6 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 7 → 5 → 7 → 5 → 6 → 2 → 4 → 5 → 7 → 5 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Each recursive call owns its subtotal. Non-list leaves contribute one and empty lists contribute zero. Cycles would violate the assumption that each descent ends.

## What changes in this version?

How far does one extra leaf propagate?　[Exercise](../exercises/035.py)

```python
def count_cards(item):
    if not isinstance(item, list):
        return 1
    total = 0
    for child in item:
        total += count_cards(child)
    return total
cards = ["entry", ["rules", ["example", "supplement"]], []]
print(count_cards(cards))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -8 +8 @@
-cards = ["entry", ["rules", ["example"]], []]
+cards = ["entry", ["rules", ["example", "supplement"]], []]
```

```text
4
```

The deepest subtotal grows by one. Each caller adds its child's result, so the final count grows from three to four.

`1 → 8 → 9 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 6 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 6 → 2 → 4 → 5 → 6 → 2 → 3 → 5 → 6 → 2 → 3 → 5 → 7 → 5 → 7 → 5 → 6 → 2 → 4 → 5 → 7 → 5 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`def count_cards(item):`|Take one node.|
|2|`if not isinstance(item, list):`|Recognize a leaf.|
|3|`return 1`|Count it once.|
|4|`total = 0`|Start a local subtotal.|
|5|`for child in item:`|Visit each child.|
|6|`total += count_cards(child)`|Wait for its count before adding.|
|7|`return total`|Send the subtotal upward.|
|8|`cards = ["entry", ["rules", ["example", "supplement"]], []]`|The deepest subtotal grows by one. Each caller adds its child's result, so the final count grows from three to four.|
|9|`print(count_cards(cards))`|Count from the root.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Why does a function print a result yet return None?

<details><summary>Suggested approach</summary>

Follow the branch that ran. Printing writes to a stream. Falling off the end returns None.

</details>

## Independent review

Add an empty branch, then a leaf. Predict each count change. Cyclic inputs need an additional guard.

[Workshop](../appendix/studio.md) · 003 When does recursion unwind?

---

[简体中文](../../book/035%20%E9%80%92%E5%BD%92%E4%B8%8E%E8%B0%83%E7%94%A8%E6%A0%88.md) · [Contents](../SUMMARY.md) · [← 034](034%20How%20a%20closure%20remembers%20the%20last%20call.md) · [036 →](036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)

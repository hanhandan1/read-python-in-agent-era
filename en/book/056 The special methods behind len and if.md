[简体中文](../../book/056%20%E7%89%B9%E6%AE%8A%E6%96%B9%E6%B3%95%E4%B8%8E%E7%9C%9F%E5%80%BC%E5%88%A4%E6%96%AD.md) · [Contents](../SUMMARY.md) · [← 055](055%20What%20happens%20when%20a%20with%20block%20ends.md) · [057 →](057%20What%20do%20type%20annotations%20guarantee.md)

Part 8 · Iteration, wrappers and resources · 56 / 158

# 056　The special methods behind len() and if

Before you start · [013 How a default turns zero retries into three](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · [043 Why create two instances of the same class?](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

An object exists but a condition skips it. Find the special method involved. Special methods let ordinary syntax ask an object to implement a protocol. A length of zero says something about the contents, while identity with None says something about absence.

## Predict the output

[Source](../examples/056.py) · [Replay guide](../visualizations/README.md)

```python
class Batch:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
batch = Batch([])
print(len(batch))
print("run" if batch else "skip")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Batch:`|Define the container.|
|2|`def __init__(self, items):`|Accept stored items.|
|3|`self.items = items`|Keep the list.|
|4|`def __len__(self):`|Implement the length protocol.|
|5|`return len(self.items)`|Delegate to the list.|
|6|`batch = Batch([])`|Build an empty batch.|
|7|`print(len(batch))`|Inspect its length.|
|8|`print("run" if batch else "skip")`|Choose an action by truth value.|

**Output**

```text
0
skip
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 6 → 3 → 7 → 5 → 8 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `__len__`　Implement length and a fallback truth test. [↗ 056](056%20The%20special%20methods%20behind%20len%20and%20if.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

## Why it works

A truth test looks for __bool__ and otherwise can use __len__. A length of zero makes this instance falsy despite its existence.

## What changes in this version?

Does an empty batch pass an identity check?　[Exercise](../exercises/056.py)

```python
class Batch:
    def __init__(self, items):
        self.items = items
    def __len__(self):
        return len(self.items)
batch = Batch([])
print(len(batch))
print("run" if batch is not None else "skip")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -8 +8 @@
-print("run" if batch else "skip")
+print("run" if batch is not None else "skip")
```

```text
0
run
```

It is a real Batch object distinct from None, so the revised branch runs.

`1 → 1 → 2 → 4 → 6 → 3 → 7 → 5 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`class Batch:`|Define the container.|
|2|`def __init__(self, items):`|Accept stored items.|
|3|`self.items = items`|Keep the list.|
|4|`def __len__(self):`|Implement the length protocol.|
|5|`return len(self.items)`|Delegate to the list.|
|6|`batch = Batch([])`|Build an empty batch.|
|7|`print(len(batch))`|Inspect its length.|
|8|`print("run" if batch is not None else "skip")`|It is a real Batch object distinct from None, so the revised branch runs.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `items`　View key and value pairs. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `__len__`　Implement length and a fallback truth test. [↗ 056](056%20The%20special%20methods%20behind%20len%20and%20if.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)

</details>

## Part review

Why does a second conversion yield an empty list?

<details><summary>Suggested approach</summary>

An exhausted generator cannot rewind. Create another generator or retain the first results.

</details>

## Independent review

A valid batch may be empty. Test an empty container separately from None.

[Workshop](../appendix/studio.md) · 066 What does a truth test call?

---

[简体中文](../../book/056%20%E7%89%B9%E6%AE%8A%E6%96%B9%E6%B3%95%E4%B8%8E%E7%9C%9F%E5%80%BC%E5%88%A4%E6%96%AD.md) · [Contents](../SUMMARY.md) · [← 055](055%20What%20happens%20when%20a%20with%20block%20ends.md) · [057 →](057%20What%20do%20type%20annotations%20guarantee.md)

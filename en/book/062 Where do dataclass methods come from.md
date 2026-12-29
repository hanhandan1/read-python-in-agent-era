[简体中文](../../book/062%20dataclass%20%E6%95%B0%E6%8D%AE%E7%B1%BB.md) · [Contents](../SUMMARY.md) · [← 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md) · [063 →](063%20Validating%20an%20unknown%20page%20count.md)

Part 9 · Type hints and data boundaries · 62 / 158

# 062　Where do dataclass methods come from?

Before you start · [031 How a default list remembers the previous user](031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md) · [043 Why create two instances of the same class?](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

A generated initializer can still give each plan its own list. Find the factory. A dataclass uses annotated fields to build routine methods. The default factory is a callable, so writing list and calling list immediately have different effects.

## Predict the output

[Source](../examples/062.py) · [Replay guide](../visualizations/README.md)

```python
from dataclasses import dataclass, field
@dataclass
class Plan:
    name: str
    steps: list[str] = field(default_factory=list)
a = Plan(name="A")
b = Plan(name="B")
a.steps.append("retrieve")
print(a, b)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from dataclasses import dataclass, field`|Load the decorator and field helper.|
|2|`@dataclass`|Generate standard methods.|
|3|`class Plan:`|Define a plan.|
|4|`name: str`|Require a name.|
|5|`steps: list[str] = field(default_factory=list)`|Request a fresh list when omitted.|
|6|`a = Plan(name="A")`|Construct plan A.|
|7|`b = Plan(name="B")`|Construct plan B.|
|8|`a.steps.append("retrieve")`|Add a step to A.|
|9|`print(a, b)`|Compare generated representations.|

**Output**

```text
Plan(name='A', steps=['retrieve']) Plan(name='B', steps=[])
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 2 → 4 → 5 → 2 → 3 → 6 → 7 → 8 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dataclass`　Generate common methods from annotated fields. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `field`　Customize one dataclass field. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `default_factory`　Create a new default by calling a factory when needed. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

dataclass reads the fields and generates methods including initialization and representation by default. A factory is invoked when a default is needed.

## What changes in this version?

Can the caller still create sharing?　[Exercise](../exercises/062.py)

```python
from dataclasses import dataclass, field
@dataclass
class Plan:
    name: str
    steps: list[str] = field(default_factory=list)
a = Plan(name="A")
b = Plan(name="B", steps=a.steps)
a.steps.append("retrieve")
print(a, b)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -7 +7 @@
-b = Plan(name="B")
+b = Plan(name="B", steps=a.steps)
```

```text
Plan(name='A', steps=['retrieve']) Plan(name='B', steps=['retrieve'])
```

Explicitly passing the first list bypasses the second factory. Appending through a then changes both displays.

`1 → 2 → 3 → 2 → 4 → 5 → 2 → 3 → 6 → 7 → 8 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`from dataclasses import dataclass, field`|Load the decorator and field helper.|
|2|`@dataclass`|Generate standard methods.|
|3|`class Plan:`|Define a plan.|
|4|`name: str`|Require a name.|
|5|`steps: list[str] = field(default_factory=list)`|Request a fresh list when omitted.|
|6|`a = Plan(name="A")`|Construct plan A.|
|7|`b = Plan(name="B", steps=a.steps)`|Explicitly passing the first list bypasses the second factory. Appending through a then changes both displays.|
|8|`a.steps.append("retrieve")`|Add a step to A.|
|9|`print(a, b)`|Compare generated representations.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dataclass`　Generate common methods from annotated fields. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `field`　Customize one dataclass field. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `default_factory`　Create a new default by calling a factory when needed. [↗ 062](062%20Where%20do%20dataclass%20methods%20come%20from.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

A default factory cannot isolate an explicitly shared list. Pass the same list twice.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/062%20dataclass%20%E6%95%B0%E6%8D%AE%E7%B1%BB.md) · [Contents](../SUMMARY.md) · [← 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md) · [063 →](063%20Validating%20an%20unknown%20page%20count.md)

[简体中文](../../book/061%20Protocol%20%E4%B8%8E%E7%BB%93%E6%9E%84%E5%8C%96%E7%B1%BB%E5%9E%8B.md) · [Contents](../SUMMARY.md) · [← 060](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md) · [062 →](062%20Where%20do%20dataclass%20methods%20come%20from.md)

Part 9 · Type hints and data boundaries · 61 / 158

# 061　Expressing caller requirements with Protocol

Before you start · [047 One call, different objects and behaviors](047%20One%20call%20different%20objects%20and%20behaviors.md) · [057 What do type annotations guarantee?](057%20What%20do%20type%20annotations%20guarantee.md)

A consumer needs only a read method. Does a data source need to inherit from a particular class? Structural typing starts from what the consumer calls. A method name alone is insufficient if its parameters or result are incompatible.

## Predict the output

[Source](../examples/061.py) · [Replay guide](../visualizations/README.md)

```python
from typing import Protocol
class Reader(Protocol):
    def read(self) -> str:
        ...
class Sample:
    def read(self) -> str:
        return "  notes  "
def count(reader: Reader) -> int:
    return len(reader.read().strip())
print(count(Sample()))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import Protocol`|Load the structural typing helper.|
|2|`class Reader(Protocol):`|State the required interface.|
|3|`def read(self) -> str:`|Require a text result.|
|4|`...`|Leave the implementation unspecified.|
|5|`class Sample:`|Define an independent class.|
|6|`def read(self) -> str:`|Provide the matching operation.|
|7|`return "  notes  "`|Return padded text.|
|8|`def count(reader: Reader) -> int:`|Accept any matching reader.|
|9|`return len(reader.read().strip())`|Trim before measuring.|
|10|`print(count(Sample()))`|Pass a concrete sample.|

**Output**

```text
5
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 2 → 3 → 5 → 5 → 6 → 8 → 10 → 9 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Protocol`　Specify required operations by structure. [↗ 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `...`　The Ellipsis literal, often a placeholder in interface declarations. [↗ 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

## Why it works

Protocol describes the operations a static checker should expect. A compatible object can satisfy it structurally. The actual call still depends on the method at runtime.

## What changes in this version?

How much padding was removed?　[Exercise](../exercises/061.py)

```python
from typing import Protocol
class Reader(Protocol):
    def read(self) -> str:
        ...
class Sample:
    def read(self) -> str:
        return "  notes  "
def count(reader: Reader) -> int:
    return len(reader.read())
print(count(Sample()))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -9 +9 @@
-    return len(reader.read().strip())
+    return len(reader.read())
```

```text
9
```

Two spaces on each side contribute four extra characters when strip is omitted.

`1 → 2 → 2 → 3 → 5 → 5 → 6 → 8 → 10 → 9 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`from typing import Protocol`|Load the structural typing helper.|
|2|`class Reader(Protocol):`|State the required interface.|
|3|`def read(self) -> str:`|Require a text result.|
|4|`...`|Leave the implementation unspecified.|
|5|`class Sample:`|Define an independent class.|
|6|`def read(self) -> str:`|Provide the matching operation.|
|7|`return "  notes  "`|Return padded text.|
|8|`def count(reader: Reader) -> int:`|Accept any matching reader.|
|9|`return len(reader.read())`|Two spaces on each side contribute four extra characters when strip is omitted.|
|10|`print(count(Sample()))`|Pass a concrete sample.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Protocol`　Specify required operations by structure. [↗ 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md)
- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `read`　Consume up to a requested size or the rest of a stream. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `->`　Declare the expected return type. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)
- `str`　Unicode text. Calling str produces a readable representation. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `...`　The Ellipsis literal, often a placeholder in interface declarations. [↗ 061](061%20Expressing%20caller%20requirements%20with%20Protocol.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `annotation`　Describe an expected type without automatically validating data. [↗ 057](057%20What%20do%20type%20annotations%20guarantee.md)

</details>

## Independent review

Both readers meet the interface. Who trims trailing whitespace?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/061%20Protocol%20%E4%B8%8E%E7%BB%93%E6%9E%84%E5%8C%96%E7%B1%BB%E5%9E%8B.md) · [Contents](../SUMMARY.md) · [← 060](060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md) · [062 →](062%20Where%20do%20dataclass%20methods%20come%20from.md)

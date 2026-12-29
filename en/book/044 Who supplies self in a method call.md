[简体中文](../../book/044%20%E5%AE%9E%E4%BE%8B%E6%96%B9%E6%B3%95%E4%B8%8E%20self.md) · [Contents](../SUMMARY.md) · [← 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md) · [045 →](045%20Why%20do%20two%20sessions%20share%20a%20history.md)

Part 7 · How objects share the work · 44 / 158

# 044　Who supplies self in a method call?

Before you start · [043 Why create two instances of the same class?](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

A method can be saved and called later. Where does it remember the meter? An instance method is a function retrieved through an object. The conventional first parameter self receives the object on which the operation acts.

## Predict the output

[Source](../examples/044.py) · [Replay guide](../visualizations/README.md)

```python
class Meter:
    def __init__(self):
        self.used = 0
    def add(self, n):
        self.used += n
meter = Meter()
record = meter.add
record(3)
Meter.add(meter, 2)
print(meter.used)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Meter:`|Define a meter.|
|2|`def __init__(self):`|Initialize each instance.|
|3|`self.used = 0`|Start at zero.|
|4|`def add(self, n):`|Accept an increment.|
|5|`self.used += n`|Update this instance.|
|6|`meter = Meter()`|Create the tracked meter.|
|7|`record = meter.add`|Save a bound method.|
|8|`record(3)`|Supply only the increment.|
|9|`Meter.add(meter, 2)`|Pass the receiver explicitly.|
|10|`print(meter.used)`|Read the tracked total.|

**Output**

```text
5
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 6 → 3 → 7 → 8 → 5 → 9 → 5 → 10`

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
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Attribute access binds the function to the instance. Calling the function through the class requires an explicit first argument.

## What changes in this version?

Which meter receives the final two units?　[Exercise](../exercises/044.py)

```python
class Meter:
    def __init__(self):
        self.used = 0
    def add(self, n):
        self.used += n
meter = Meter()
record = meter.add
record(3)
Meter.add(Meter(), 2)
print(meter.used)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -9 +9 @@
-Meter.add(meter, 2)
+Meter.add(Meter(), 2)
```

```text
3
```

A temporary instance receives them. The saved meter still holds three.

`1 → 1 → 2 → 4 → 6 → 3 → 7 → 8 → 5 → 9 → 3 → 5 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`class Meter:`|Define a meter.|
|2|`def __init__(self):`|Initialize each instance.|
|3|`self.used = 0`|Start at zero.|
|4|`def add(self, n):`|Accept an increment.|
|5|`self.used += n`|Update this instance.|
|6|`meter = Meter()`|Create the tracked meter.|
|7|`record = meter.add`|Save a bound method.|
|8|`record(3)`|Supply only the increment.|
|9|`Meter.add(Meter(), 2)`|A temporary instance receives them. The saved meter still holds three.|
|10|`print(meter.used)`|Read the tracked total.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `add`　Insert a member into a set. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

The instance passed to the unbound method receives the update. A successful call can change another meter.

[Workshop](../appendix/studio.md) · 061 Who supplies self?

---

[简体中文](../../book/044%20%E5%AE%9E%E4%BE%8B%E6%96%B9%E6%B3%95%E4%B8%8E%20self.md) · [Contents](../SUMMARY.md) · [← 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md) · [045 →](045%20Why%20do%20two%20sessions%20share%20a%20history.md)

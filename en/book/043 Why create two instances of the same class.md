[简体中文](../../book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md) · [Contents](../SUMMARY.md) · [← 042](042%20Matching%20the%20shape%20of%20a%20message.md) · [044 →](044%20Who%20supplies%20self%20in%20a%20method%20call.md)

Part 7 · How objects share the work · 43 / 158

# 043　Why create two instances of the same class?

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md) · [033 What does a name mean inside a function?](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

> At each dot, ask who owns the data and who implements the action.

```mermaid
flowchart LR
    N0["Call class"] --> N1["Create instance"] --> N2["Set attributes"] --> N3["Bind method"] --> N4["Read or update state"]
```

Two tasks start with identical titles. Can editing one rename the other? A class describes how instances are constructed and what operations they offer. Calling a class produces an instance with its own identity. Attributes store state on that instance.

## Predict the output

[Source](../examples/043.py) · [Replay guide](../visualizations/README.md)

```python
class Task:
    def __init__(self, title):
        self.title = title
a = Task("Sea")
b = Task("Sea")
a.title = "Hill"
print(a.title, b.title)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Task:`|Define the task type.|
|2|`def __init__(self, title):`|Receive the instance and title.|
|3|`self.title = title`|Store the title on this instance.|
|4|`a = Task("Sea")`|Construct the first task.|
|5|`b = Task("Sea")`|Construct a second task.|
|6|`a.title = "Hill"`|Change only the first title.|
|7|`print(a.title, b.title)`|Read both fields.|

**Output**

```text
Hill Sea
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 3 → 5 → 3 → 6 → 7`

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
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Each class call normally creates a fresh instance. A field assignment changes the selected object's attribute. Compare identities when names seem linked.

## What changes in this version?

What if both names refer to one task?　[Exercise](../exercises/043.py)

```python
class Task:
    def __init__(self, title):
        self.title = title
a = Task("Sea")
b = a
a.title = "Hill"
print(a.title, b.title)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-b = Task("Sea")
+b = a
```

```text
Hill Hill
```

Assigning b from a skips construction. Both lookups then see Hill.

`1 → 1 → 2 → 4 → 3 → 5 → 6 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`class Task:`|Define the task type.|
|2|`def __init__(self, title):`|Receive the instance and title.|
|3|`self.title = title`|Store the title on this instance.|
|4|`a = Task("Sea")`|Construct the first task.|
|5|`b = a`|Assigning b from a skips construction. Both lookups then see Hill.|
|6|`a.title = "Hill"`|Change only the first title.|
|7|`print(a.title, b.title)`|Read both fields.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `__init__`　Initialize a newly created instance. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Use two distinct task names. If one update leaks, count how many instances were constructed.

[Workshop](../appendix/studio.md) · 060 Are the instances independent?

---

[简体中文](../../book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md) · [Contents](../SUMMARY.md) · [← 042](042%20Matching%20the%20shape%20of%20a%20message.md) · [044 →](044%20Who%20supplies%20self%20in%20a%20method%20call.md)

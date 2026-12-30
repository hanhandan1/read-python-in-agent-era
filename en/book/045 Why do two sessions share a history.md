[简体中文](../../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md) · [Contents](../SUMMARY.md) · [← 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md) · [046 →](046%20Finding%20the%20next%20implementation%20with%20super.md)

Part 7 · How objects share the work · 45 / 158

# 045　Why do two sessions share a history?

Before you start · [017 When does a list change in place?](017%20When%20does%20a%20list%20change%20in%20place.md) · [044 Who supplies self in a method call?](044%20Who%20supplies%20self%20in%20a%20method%20call.md)

A fresh chat unexpectedly shows another user's question. Find where the list was created. Follow the indentation to decide whether an assignment belongs to the class body or to an initializer. A class-level value can be found through many instances.

## Predict the output

[Source](../examples/045.py) · [Replay guide](../visualizations/README.md)

```python
class Chat:
    history = []
a = Chat()
b = Chat()
a.history.append("A")
print(b.history)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Chat:`|Define the chat type.|
|2|`history = []`|The class body creates one list. Until an instance defines its own history, it finds this same list on the class.|
|3|`a = Chat()`|Create the first chat.|
|4|`b = Chat()`|Create the second chat.|
|5|`a.history.append("A")`|Append through a shared reference.|
|6|`print(b.history)`|Inspect the other chat.|

**Output**

```text
['A']
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The class body runs once. With no instance attribute, both lookups reach the class list. Allocate history in the initializer for independent chats.

## What changes in this version?

Does assignment through a affect b?　[Exercise](../exercises/045.py)

```python
class Chat:
    history = []
a = Chat()
b = Chat()
a.history = ["A"]
print(b.history)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-a.history.append("A")
+a.history = ["A"]
```

```text
[]
```

Assignment creates an instance attribute on a. The class list visible through b stays empty.

`1 → 1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`class Chat:`|Define the chat type.|
|2|`history = []`|The class body creates one list. Until an instance defines its own history, it finds this same list on the class.|
|3|`a = Chat()`|Create the first chat.|
|4|`b = Chat()`|Create the second chat.|
|5|`a.history = ["A"]`|Assignment creates an instance attribute on a. The class list visible through b stays empty.|
|6|`print(b.history)`|Inspect the other chat.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Inspect a.__dict__ and Chat.history before and after append. Then assign a new list to a.history. Which operation creates an instance attribute?

[Workshop](../appendix/studio.md) · 005 Which history do the sessions share?

---

[简体中文](../../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md) · [Contents](../SUMMARY.md) · [← 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md) · [046 →](046%20Finding%20the%20next%20implementation%20with%20super.md)

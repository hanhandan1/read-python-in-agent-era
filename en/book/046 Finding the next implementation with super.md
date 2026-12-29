[简体中文](../../book/046%20%E7%BB%A7%E6%89%BF%E4%B8%8E%20super.md) · [Contents](../SUMMARY.md) · [← 045](045%20Why%20do%20two%20sessions%20share%20a%20history.md) · [047 →](047%20One%20call%20different%20objects%20and%20behaviors.md)

Part 7 · How objects share the work · 46 / 158

# 046　Finding the next implementation with super()

Before you start · [044 Who supplies self in a method call?](044%20Who%20supplies%20self%20in%20a%20method%20call.md)

A tagged writer extends an existing cleanup rule. Follow the call behind super. A subclass can override an operation while still relying on a step defined earlier in the inheritance hierarchy. Look at the order of delegation and formatting.

## Predict the output

[Source](../examples/046.py) · [Replay guide](../visualizations/README.md)

```python
class Writer:
    def render(self, text):
        return text.strip()
class Tagged(Writer):
    def render(self, text):
        clean = super().render(text)
        return "source=" + clean
print(repr(Tagged().render("  index  ")))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Writer:`|Define the base writer.|
|2|`def render(self, text):`|Specify the rendering operation.|
|3|`return text.strip()`|Trim the input.|
|4|`class Tagged(Writer):`|Derive a specialized writer.|
|5|`def render(self, text):`|Override the same method.|
|6|`clean = super().render(text)`|Delegate cleanup along the lookup order.|
|7|`return "source=" + clean`|Prefix the cleaned value.|
|8|`print(repr(Tagged().render("  index  ")))`|Render padded text and expose its boundaries.|

**Output**

```text
'source=index'
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 4 → 5 → 8 → 6 → 3 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `super`　Continue lookup after a class in the method resolution order. [↗ 046](046%20Finding%20the%20next%20implementation%20with%20super.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

super continues lookup after the current class in the method resolution order. Here the base method trims the text before tagging.

## What changes in this version?

Which spaces survive if cleanup is bypassed?　[Exercise](../exercises/046.py)

```python
class Writer:
    def render(self, text):
        return text.strip()
class Tagged(Writer):
    def render(self, text):
        clean = text
        return "source=" + clean
print(repr(Tagged().render("  index  ")))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-        clean = super().render(text)
+        clean = text
```

```text
'source=  index  '
```

Both leading and trailing spaces remain inside the tagged result. repr makes them visible.

`1 → 1 → 2 → 4 → 4 → 5 → 8 → 6 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`class Writer:`|Define the base writer.|
|2|`def render(self, text):`|Specify the rendering operation.|
|3|`return text.strip()`|Trim the input.|
|4|`class Tagged(Writer):`|Derive a specialized writer.|
|5|`def render(self, text):`|Override the same method.|
|6|`clean = text`|Both leading and trailing spaces remain inside the tagged result. repr makes them visible.|
|7|`return "source=" + clean`|Prefix the cleaned value.|
|8|`print(repr(Tagged().render("  index  ")))`|Render padded text and expose its boundaries.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `repr`　Show a debugging representation including escapes. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

If a subclass loses a common prefix, trace the method resolution order and locate the skipped super call.

[Workshop](../appendix/studio.md) · 062 Where does super continue?

---

[简体中文](../../book/046%20%E7%BB%A7%E6%89%BF%E4%B8%8E%20super.md) · [Contents](../SUMMARY.md) · [← 045](045%20Why%20do%20two%20sessions%20share%20a%20history.md) · [047 →](047%20One%20call%20different%20objects%20and%20behaviors.md)

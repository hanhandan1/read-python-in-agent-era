[简体中文](../../book/047%20%E5%A4%9A%E6%80%81%E4%B8%8E%E6%96%B9%E6%B3%95%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 046](046%20Finding%20the%20next%20implementation%20with%20super.md) · [048 →](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md)

Part 7 · How objects share the work · 47 / 158

# 047　One call, different objects and behaviors

Before you start · [044 Who supplies self in a method call?](044%20Who%20supplies%20self%20in%20a%20method%20call.md)

Two renderers accept the same record but produce different reports. Where is the choice made? Polymorphism lets a caller use the same operation on different objects. Start at the object passed by the caller and identify the method that will serve this particular request.

## Predict the output

[Source](../examples/047.py) · [Replay guide](../visualizations/README.md)

```python
class Compact:
    def render(self, row):
        return row["title"]
class Detailed:
    def render(self, row):
        return f"{row['title']} p.{row['page']}"
def report(renderer, row):
    return renderer.render(row)
print(report(Detailed(), {"title": "preface", "page": 2}))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`class Compact:`|Define compact output.|
|2|`def render(self, row):`|Accept one record.|
|3|`return row["title"]`|Extract its title.|
|4|`class Detailed:`|Define detailed output.|
|5|`def render(self, row):`|Keep the same calling convention.|
|6|`return f"{row['title']} p.{row['page']}"`|Interpolate title and page.|
|7|`def report(renderer, row):`|Take a renderer as a dependency.|
|8|`return renderer.render(row)`|Delegate to its method.|
|9|`print(report(Detailed(), {"title": "preface", "page": 2}))`|Supply a detailed renderer.|

**Output**

```text
preface p.2
```

<details><summary>Main-thread line events</summary>

`1 → 1 → 2 → 4 → 4 → 5 → 7 → 9 → 8 → 6`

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
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The caller supplies an object. Method lookup on that object selects the implementation. The report function needs no type switch.

## What changes in this version?

Which field disappears in compact mode?　[Exercise](../exercises/047.py)

```python
class Compact:
    def render(self, row):
        return row["title"]
class Detailed:
    def render(self, row):
        return f"{row['title']} p.{row['page']}"
def report(renderer, row):
    return renderer.render(row)
print(report(Compact(), {"title": "preface", "page": 2}))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -9 +9 @@
-print(report(Detailed(), {"title": "preface", "page": 2}))
+print(report(Compact(), {"title": "preface", "page": 2}))
```

```text
preface
```

The compact renderer reads just the title, so the page remains in the record but disappears from the result.

`1 → 1 → 2 → 4 → 4 → 5 → 7 → 9 → 8 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`class Compact:`|Define compact output.|
|2|`def render(self, row):`|Accept one record.|
|3|`return row["title"]`|Extract its title.|
|4|`class Detailed:`|Define detailed output.|
|5|`def render(self, row):`|Keep the same calling convention.|
|6|`return f"{row['title']} p.{row['page']}"`|Interpolate title and page.|
|7|`def report(renderer, row):`|Take a renderer as a dependency.|
|8|`return renderer.render(row)`|Delegate to its method.|
|9|`print(report(Compact(), {"title": "preface", "page": 2}))`|The compact renderer reads just the title, so the page remains in the record but disappears from the result.|

- `class`　Execute a class body and create a type. [↗ 043](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `self`　Conventional first parameter for an instance method. [↗ 044](044%20Who%20supplies%20self%20in%20a%20method%20call.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Keep input fixed and swap the reporter. Does the caller rely on one implementation's formatting?

[Workshop](../appendix/studio.md) · 063 Why does dispatch change the result?

---

[简体中文](../../book/047%20%E5%A4%9A%E6%80%81%E4%B8%8E%E6%96%B9%E6%B3%95%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 046](046%20Finding%20the%20next%20implementation%20with%20super.md) · [048 →](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md)

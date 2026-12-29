[简体中文](../../book/113%20%E8%B0%83%E7%94%A8%E9%93%BE%E4%B8%8E%E6%95%B0%E6%8D%AE%E6%BA%90.md) · [Contents](../SUMMARY.md) · [← 112](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md) · [114 →](114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md)

Part 17 · Reviewing changes and testing fixes · 113 / 158

# 113　Following calls from entry point to data source

Before you start · [048 Composition with a retriever and an assistant](048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md) · [066 What does the main guard prevent?](066%20What%20does%20the%20main%20guard%20prevent.md)

> Turn a vague requirement into a claim you can test with a small counterexample.

```mermaid
flowchart LR
    N0["Confirm requirements"] --> N1["Trace calls"] --> N2["Find counterexample"] --> N3["Review diff"] --> N4["Test for regressions"]
```

A page number reaches the terminal through three functions. Trace calls downward and returned values upward. Reading from top to bottom reveals definitions. Reading from the entry point reveals the order in which those definitions actually do work.

## Predict the output

[Source](../examples/113.py) · [Replay guide](../visualizations/README.md)

```python
def main():
    print("enter main")
    print(render("iterator"))
def render(topic):
    print("enter service")
    page = lookup(topic)
    return f"{topic} on page {page}"
def lookup(topic):
    print("enter index")
    return {"iterator": 19}[topic]
main()
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def main():`|Define the entry function.|
|2|`print("enter main")`|Mark entry.|
|3|`print(render("iterator"))`|Wait for the rendered answer before printing.|
|4|`def render(topic):`|Define the formatting service.|
|5|`print("enter service")`|Mark the service boundary.|
|6|`page = lookup(topic)`|Ask the index for data.|
|7|`return f"{topic} on page {page}"`|Build the reference.|
|8|`def lookup(topic):`|Define the lookup.|
|9|`print("enter index")`|Mark the data boundary.|
|10|`return {"iterator": 19}[topic]`|Read the page by topic.|
|11|`main()`|Start after all definitions.|

**Output**

```text
enter main
enter service
enter index
iterator on page 19
```

<details><summary>Main-thread line events</summary>

`1 → 4 → 8 → 11 → 2 → 3 → 5 → 6 → 9 → 10 → 7`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

## Why it works

Definitions establish names before main runs. The index supplies the number, the service formats it and the entry point displays it. Change the source when the underlying record is wrong.

## What changes in this version?

Which messages change after correcting the page?　[Exercise](../exercises/113.py)

```python
def main():
    print("enter main")
    print(render("iterator"))
def render(topic):
    print("enter service")
    page = lookup(topic)
    return f"{topic} on page {page}"
def lookup(topic):
    print("enter index")
    return {"iterator": 26}[topic]
main()
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -10 +10 @@
-    return {"iterator": 19}[topic]
+    return {"iterator": 26}[topic]
```

```text
enter main
enter service
enter index
iterator on page 26
```

The entry sequence stays fixed. Only the final formatted reference changes to page twenty-six.

`1 → 4 → 8 → 11 → 2 → 3 → 5 → 6 → 9 → 10 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`def main():`|Define the entry function.|
|2|`print("enter main")`|Mark entry.|
|3|`print(render("iterator"))`|Wait for the rendered answer before printing.|
|4|`def render(topic):`|Define the formatting service.|
|5|`print("enter service")`|Mark the service boundary.|
|6|`page = lookup(topic)`|Ask the index for data.|
|7|`return f"{topic} on page {page}"`|Build the reference.|
|8|`def lookup(topic):`|Define the lookup.|
|9|`print("enter index")`|Mark the data boundary.|
|10|`return {"iterator": 26}[topic]`|The entry sequence stays fixed. Only the final formatted reference changes to page twenty-six.|
|11|`main()`|Start after all definitions.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

</details>

## Independent review

Trace a changed page number back to its first data source.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/113%20%E8%B0%83%E7%94%A8%E9%93%BE%E4%B8%8E%E6%95%B0%E6%8D%AE%E6%BA%90.md) · [Contents](../SUMMARY.md) · [← 112](112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md) · [114 →](114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md)

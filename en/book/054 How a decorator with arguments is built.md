[简体中文](../../book/054%20%E5%B8%A6%E5%8F%82%E6%95%B0%E7%9A%84%E8%A3%85%E9%A5%B0%E5%99%A8.md) · [Contents](../SUMMARY.md) · [← 053](053%20Where%20does%20a%20decorated%20name%20point.md) · [055 →](055%20What%20happens%20when%20a%20with%20block%20ends.md)

Part 8 · Iteration, wrappers and resources · 54 / 158

# 054　How a decorator with arguments is built

Before you start · [053 Where does a decorated name point?](053%20Where%20does%20a%20decorated%20name%20point.md)

A tool name is available before a function is called. Separate registration time from execution time. A parameterized decorator adds a layer. First evaluate the outer expression to obtain a decorator, then apply that decorator to the function being defined.

## Predict the output

[Source](../examples/054.py) · [Replay guide](../visualizations/README.md)

```python
registry = {}
def tool(name):
    def register(fn):
        registry[name] = fn
        return fn
    return register
@tool("length")
def size(text):
    return len(text)
print(registry["length"]("π€"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`registry = {}`|Start an empty registry.|
|2|`def tool(name):`|Capture the external name.|
|3|`def register(fn):`|Receive the decorated function.|
|4|`registry[name] = fn`|Register the function object.|
|5|`return fn`|Preserve the original binding.|
|6|`return register`|Return the decorator.|
|7|`@tool("length")`|Choose the tool name.|
|8|`def size(text):`|Define the implementation.|
|9|`return len(text)`|Count code points.|
|10|`print(registry["length"]("π€"))`|Look up the registered function and call it.|

**Output**

```text
2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 7 → 3 → 6 → 8 → 7 → 4 → 5 → 8 → 10 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The outer call captures the public name. The inner decorator stores a function object and returns it. A later dictionary lookup retrieves something callable.

## What changes in this version?

Will counting encoded bytes give the same answer?　[Exercise](../exercises/054.py)

```python
registry = {}
def tool(name):
    def register(fn):
        registry[name] = fn
        return fn
    return register
@tool("length")
def size(text):
    return len(text.encode("utf-8"))
print(registry["length"]("π€"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -9 +9 @@
-    return len(text)
+    return len(text.encode("utf-8"))
```

```text
5
```

The two symbols occupy two and three UTF-8 bytes respectively. The byte count is five while the character count is two.

`1 → 2 → 7 → 3 → 6 → 8 → 7 → 4 → 5 → 8 → 10 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`registry = {}`|Start an empty registry.|
|2|`def tool(name):`|Capture the external name.|
|3|`def register(fn):`|Receive the decorated function.|
|4|`registry[name] = fn`|Register the function object.|
|5|`return fn`|Preserve the original binding.|
|6|`return register`|Return the decorator.|
|7|`@tool("length")`|Choose the tool name.|
|8|`def size(text):`|Define the implementation.|
|9|`return len(text.encode("utf-8"))`|The two symbols occupy two and three UTF-8 bytes respectively. The byte count is five while the character count is two.|
|10|`print(registry["length"]("π€"))`|Look up the registered function and call it.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `@`　Apply a decorator at definition time. [↗ 053](053%20Where%20does%20a%20decorated%20name%20point.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Is the limit in characters or UTF-8 bytes? Use a non-ASCII input.

[Workshop](../appendix/studio.md) · 051 What runs first in the factory?

---

[简体中文](../../book/054%20%E5%B8%A6%E5%8F%82%E6%95%B0%E7%9A%84%E8%A3%85%E9%A5%B0%E5%99%A8.md) · [Contents](../SUMMARY.md) · [← 053](053%20Where%20does%20a%20decorated%20name%20point.md) · [055 →](055%20What%20happens%20when%20a%20with%20block%20ends.md)

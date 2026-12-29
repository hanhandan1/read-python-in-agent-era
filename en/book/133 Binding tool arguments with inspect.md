[简体中文](../../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [Contents](../SUMMARY.md) · [← 132](132%20Closure%20cells%20in%20bytecode.md) · [134 →](134%20Environments%20and%20dependency%20constraints.md)

Part 20 · From data structures to replaceable components · 133 / 158

# 133　Binding tool arguments with inspect

Before you start · [039 Reading * and ** in tool calls](039%20Reading%20and%20in%20tool%20calls.md) · [057 What do type annotations guarantee?](057%20What%20do%20type%20annotations%20guarantee.md)

A tool promises a path and a line number. Can we catch a misspelled argument before opening anything?

## Predict the output

[Source](../examples/133.py) · [Replay guide](../visualizations/README.md)

```python
import inspect
def show(path, *, line=1):
    return path, line
args = {"line": 3}
try:
    bound = inspect.signature(show).bind("demo.py", **args)
    bound.apply_defaults()
    print(bound.arguments)
except TypeError:
    print("invalid")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import inspect`|Load inspection tools.|
|2|`def show(path, *, line=1):`|Require a keyword for line.|
|3|`return path, line`|This body stays idle.|
|4|`args = {"line": 3}`|Simulate a proposal.|
|5|`try:`|Guard argument binding.|
|6|`bound = inspect.signature(show).bind("demo.py", **args)`|Expand the fields against the signature.|
|7|`bound.apply_defaults()`|Fill omitted defaults.|
|8|`print(bound.arguments)`|Inspect parameter bindings.|
|9|`except TypeError:`|Catch a signature mismatch.|
|10|`print("invalid")`|Stop before dispatch.|

**Output**

```text
{'path': 'demo.py', 'line': 3}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 4 → 5 → 6 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Signature.bind`　Match supplied arguments to a signature and return BoundArguments without calling the body. [↗ 133](133%20Binding%20tool%20arguments%20with%20inspect.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `TypeError`　An operation received an incompatible type. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)

## Why it works

inspect.signature builds a signature. Signature.bind matches arguments by parameter kind and returns BoundArguments without executing the function. Annotations still need validation. Check the allowed path and a positive line number separately.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Will an unknown key silently select the default?　[Exercise](../exercises/133.py)

```python
import inspect
def show(path, *, line=1):
    return path, line
args = {"lines": 3}
try:
    bound = inspect.signature(show).bind("demo.py", **args)
    bound.apply_defaults()
    print(bound.arguments)
except TypeError:
    print("invalid")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-args = {"line": 3}
+args = {"lines": 3}
```

```text
invalid
```

An unexpected keyword raises TypeError. Omitting line without extra keys lets apply_defaults supply one.

`1 → 2 → 4 → 5 → 6 → 9 → 10`

|Line|Source|What happens|
|---:|---|---|
|1|`import inspect`|Load inspection tools.|
|2|`def show(path, *, line=1):`|Require a keyword for line.|
|3|`return path, line`|This body stays idle.|
|4|`args = {"lines": 3}`|An unexpected keyword raises TypeError. Omitting line without extra keys lets apply_defaults supply one.|
|5|`try:`|Guard argument binding.|
|6|`bound = inspect.signature(show).bind("demo.py", **args)`|Expand the fields against the signature.|
|7|`bound.apply_defaults()`|Fill omitted defaults.|
|8|`print(bound.arguments)`|Inspect parameter bindings.|
|9|`except TypeError:`|Catch a signature mismatch.|
|10|`print("invalid")`|Stop before dispatch.|

- `Signature.bind`　Match supplied arguments to a signature and return BoundArguments without calling the body. [↗ 133](133%20Binding%20tool%20arguments%20with%20inspect.md)
- `**`　Raise to a power or unpack keyword arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `TypeError`　An operation received an incompatible type. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)

</details>

## Independent review

Misspell a keyword. Does binding fail before the function body runs?

[Workshop](../appendix/studio.md) · 052 What does argument binding reject?

---

[简体中文](../../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [Contents](../SUMMARY.md) · [← 132](132%20Closure%20cells%20in%20bytecode.md) · [134 →](134%20Environments%20and%20dependency%20constraints.md)

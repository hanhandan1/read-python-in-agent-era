[简体中文](../../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 131](131%20A%20queue%20for%20shortest%20dependency%20paths.md) · [133 →](133%20Binding%20tool%20arguments%20with%20inspect.md)

Part 20 · From data structures to replaceable components · 132 / 158

# 132　Closure cells in bytecode

Before you start · [007 From source code to bytecode](007%20From%20source%20code%20to%20bytecode.md) · [034 How a closure remembers the last call](034%20How%20a%20closure%20remembers%20the%20last%20call.md)

Two plugins share a function body yet see different settings. Where does the interpreter find an enclosing variable?

## Predict the output

[Source](../examples/132.py) · [Replay guide](../visualizations/README.md)

```python
import dis
def build(limit):
    return lambda: limit
read = build(4)
ops = [i.opname for i in dis.get_instructions(read)]
print(read(), read.__code__.co_freevars, "LOAD_DEREF" in ops)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import dis`|Load bytecode inspection.|
|2|`def build(limit):`|Accept a per-call value.|
|3|`return lambda: limit`|Return a function for later evaluation.|
|4|`read = build(4)`|Keep the inner function.|
|5|`ops = [i.opname for i in dis.get_instructions(read)]`|Extract operation names.|
|6|`print(read(), read.__code__.co_freevars, "LOAD_DEREF" in ops)`|Compare result, free variables and lookup operation.|

**Output**

```text
4 ('limit',) True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 4 → 3 → 5 → 5 → 5 → 5 → 5 → 6 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `co_freevars`　Names of free variables in a code object, ordered like the function's closure cells. [↗ 132](132%20Closure%20cells%20in%20bytecode.md)
- `dis`　Inspect interpreter instructions for a function or code object. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

## Why it works

CPython analyzes scopes at compile time. co_freevars names the free variables and __closure__ supplies cells in that order. Look for LOAD_DEREF via dis.get_instructions. Searching only globals misses factory settings.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Will the literal still require a closure cell?　[Exercise](../exercises/132.py)

```python
import dis
def build(limit):
    return lambda: 4
read = build(4)
ops = [i.opname for i in dis.get_instructions(read)]
print(read(), read.__code__.co_freevars, "LOAD_DEREF" in ops)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-    return lambda: limit
+    return lambda: 4
```

```text
4 () False
```

The function no longer references limit. Its free-variable tuple is empty even though the result is unchanged.

`1 → 2 → 4 → 3 → 5 → 5 → 5 → 6 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`import dis`|Load bytecode inspection.|
|2|`def build(limit):`|Accept a per-call value.|
|3|`return lambda: 4`|The function no longer references limit. Its free-variable tuple is empty even though the result is unchanged.|
|4|`read = build(4)`|Keep the inner function.|
|5|`ops = [i.opname for i in dis.get_instructions(read)]`|Extract operation names.|
|6|`print(read(), read.__code__.co_freevars, "LOAD_DEREF" in ops)`|Compare result, free variables and lookup operation.|

- `co_freevars`　Names of free variables in a code object, ordered like the function's closure cells. [↗ 132](132%20Closure%20cells%20in%20bytecode.md)
- `dis`　Inspect interpreter instructions for a function or code object. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)
- `lambda`　Create a function from one expression. [↗ 040](040%20The%20key%20function%20behind%20a%20sort.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

</details>

## Independent review

Replace the free variable with a literal and compare captured names across interpreter versions.

[Workshop](../appendix/studio.md) · 059 Where does the free variable live?

---

[简体中文](../../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [Contents](../SUMMARY.md) · [← 131](131%20A%20queue%20for%20shortest%20dependency%20paths.md) · [133 →](133%20Binding%20tool%20arguments%20with%20inspect.md)

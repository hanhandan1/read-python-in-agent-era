[简体中文](../../book/070%20%E6%A8%A1%E5%9D%97%E7%BC%93%E5%AD%98.md) · [Contents](../SUMMARY.md) · [← 069](069%20Which%20configuration%20takes%20precedence.md) · [071 →](071%20Reading%20path%20components%20with%20pathlib.md)

Part 10 · Modules, entry points and configuration · 70 / 158

# 070　Why a second import reuses the module

Before you start · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

Repeated imports often appear to load a file twice. Compare object identity before assuming duplicate initialization. A loaded module is an object. Looking it up under a second local name usually reuses the existing entry. A cache is one reason a running process can retain old state.

## Predict the output

[Source](../examples/070.py) · [Replay guide](../visualizations/README.md)

```python
import sys
import json as first
import json as second
print(first is second)
print(first is sys.modules["json"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import sys`|Access interpreter state.|
|2|`import json as first`|Bind the JSON module.|
|3|`import json as second`|Request it again under a second name.|
|4|`print(first is second)`|Compare the aliases.|
|5|`print(first is sys.modules["json"])`|Verify the cache entry.|

**Output**

```text
True
True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `modules`　The interpreter's mapping of loaded module names to objects. [↗ 070](070%20Why%20a%20second%20import%20reuses%20the%20module.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

The import system normally reuses a loaded module under its fully qualified key in sys.modules. An alias only changes the receiving name.

## What changes in this version?

Which identity test changes with a different second import?　[Exercise](../exercises/070.py)

```python
import sys
import json as first
import sys as second
print(first is second)
print(first is sys.modules["json"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-import json as second
+import sys as second
```

```text
False
True
```

The two aliases refer to different modules. The first still matches the cached JSON module.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import sys`|Access interpreter state.|
|2|`import json as first`|Bind the JSON module.|
|3|`import sys as second`|The two aliases refer to different modules. The first still matches the cached JSON module.|
|4|`print(first is second)`|Compare the aliases.|
|5|`print(first is sys.modules["json"])`|Verify the cache entry.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `modules`　The interpreter's mapping of loaded module names to objects. [↗ 070](070%20Why%20a%20second%20import%20reuses%20the%20module.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Why might editing a configuration file do nothing?

<details><summary>Suggested approach</summary>

Verify the path, environment overrides and whether startup cached an older value.

</details>

## Independent review

A new import alias may still point to the same module. Inspect the cache key.

[Workshop](../appendix/studio.md) · 057 Which module survives a second import?

---

[简体中文](../../book/070%20%E6%A8%A1%E5%9D%97%E7%BC%93%E5%AD%98.md) · [Contents](../SUMMARY.md) · [← 069](069%20Which%20configuration%20takes%20precedence.md) · [071 →](071%20Reading%20path%20components%20with%20pathlib.md)

[简体中文](../../book/065%20%E5%8C%85%E4%B8%8E%E5%AD%90%E6%A8%A1%E5%9D%97.md) · [Contents](../SUMMARY.md) · [← 064](064%20Which%20name%20does%20import%20introduce.md) · [066 →](066%20What%20does%20the%20main%20guard%20prevent.md)

Part 10 · Modules, entry points and configuration · 65 / 158

# 065　Following a package path to a submodule

Before you start · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

A dotted import has a parent package, a module and a function. Which names describe which level? A package organizes modules below a shared name. The dotted import path can lead through the package to the module and on to a particular function.

## Predict the output

[Source](../examples/065.py) · [Replay guide](../visualizations/README.md)

```python
import urllib.parse
from urllib.parse import urlsplit
print(urllib.parse.__package__)
print(urlsplit.__module__)
print(urlsplit is urllib.parse.urlsplit)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import urllib.parse`|Load the submodule through its package.|
|2|`from urllib.parse import urlsplit`|Bind the function locally.|
|3|`print(urllib.parse.__package__)`|Read the package context.|
|4|`print(urlsplit.__module__)`|Inspect the function's origin.|
|5|`print(urlsplit is urllib.parse.urlsplit)`|Compare both references.|

**Output**

```text
urllib
urllib.parse
True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `urlsplit`　Separate a URL into components. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `__package__`　Package context used for relative imports. [↗ 065](065%20Following%20a%20package%20path%20to%20a%20submodule.md)
- `__module__`　The defining module of a function or class. [↗ 065](065%20Following%20a%20package%20path%20to%20a%20submodule.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

## Why it works

The package marker on this submodule identifies urllib. The function's defining module is urllib.parse. Importing it directly gives another reference to the same object.

## What changes in this version?

What does the submodule call itself?　[Exercise](../exercises/065.py)

```python
import urllib.parse
from urllib.parse import urlsplit
print(urllib.parse.__name__)
print(urlsplit.__module__)
print(urlsplit is urllib.parse.urlsplit)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-print(urllib.parse.__package__)
+print(urllib.parse.__name__)
```

```text
urllib.parse
urllib.parse
True
```

Its full name is urllib.parse, matching the function's module here. The identity check remains true.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import urllib.parse`|Load the submodule through its package.|
|2|`from urllib.parse import urlsplit`|Bind the function locally.|
|3|`print(urllib.parse.__name__)`|Its full name is urllib.parse, matching the function's module here. The identity check remains true.|
|4|`print(urlsplit.__module__)`|Inspect the function's origin.|
|5|`print(urlsplit is urllib.parse.urlsplit)`|Compare both references.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `urlsplit`　Separate a URL into components. [↗ 078](078%20What%20happens%20to%20in%20a%20search%20query.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `__module__`　The defining module of a function or class. [↗ 065](065%20Following%20a%20package%20path%20to%20a%20submodule.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

</details>

## Independent review

Check the qualified module name and parent package before resolving a relative import.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/065%20%E5%8C%85%E4%B8%8E%E5%AD%90%E6%A8%A1%E5%9D%97.md) · [Contents](../SUMMARY.md) · [← 064](064%20Which%20name%20does%20import%20introduce.md) · [066 →](066%20What%20does%20the%20main%20guard%20prevent.md)

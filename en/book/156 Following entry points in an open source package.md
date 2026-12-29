[简体中文](../../book/156%20%E6%B2%BF%E5%8C%85%E5%85%A5%E5%8F%A3%E8%AF%BB%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE.md) · [Contents](../SUMMARY.md) · [← 155](155%20Deployment%20and%20tail%20latency.md) · [157 →](157%20Reviewing%20an%20AI%20generated%20change.md)

Part 25 · From an interface to a tested coding assistant · 156 / 158

# 156　Following entry points in an open-source package

Before you start · [150 Locating edits with the AST](150%20Locating%20edits%20with%20the%20AST.md) · [116 Spotting behavior changes in a Git diff](116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

A repository contains several main functions. Which one gets control when the user runs a command?

## Predict the output

[Source](../examples/156.py) · [Replay guide](../visualizations/README.md)

```python
import tomllib
config = '[project.scripts]\nreader = "reader.cli:main"'
table = tomllib.loads(config)
entry = table["project"]["scripts"]["reader"]
module, attr = entry.split(":", 1)
print(module, attr)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import tomllib`|Load the standard TOML parser.|
|2|`config = '[project.scripts]\nreader = "reader.cli:main"'`|Model a console script entry.|
|3|`table = tomllib.loads(config)`|Parse nested tables.|
|4|`entry = table["project"]["scripts"]["reader"]`|Look up the command.|
|5|`module, attr = entry.split(":", 1)`|Split once at the colon.|
|6|`print(module, attr)`|Identify module and callable.|

**Output**

```text
reader.cli main
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `tomllib.loads`　Parse TOML text into a dictionary. Table names introduce nested keys. [↗ 156](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)
- `split`　Divide text into a list using a delimiter or whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

Read project.scripts in pyproject.toml, then split the module and attribute. Check installed entry metadata and inspect.getsourcefile for trusted code. Editing the first matching filename may fix an example copy. Reproduce the failure on an isolated branch first.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Does changing the right side require a different module?　[Exercise](../exercises/156.py)

```python
import tomllib
config = '[project.scripts]\nreader = "reader.cli:review"'
table = tomllib.loads(config)
entry = table["project"]["scripts"]["reader"]
module, attr = entry.split(":", 1)
print(module, attr)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-config = '[project.scripts]\nreader = "reader.cli:main"'
+config = '[project.scripts]\nreader = "reader.cli:review"'
```

```text
reader.cli review
```

The module remains reader.cli. The wrapper now resolves review. Verify that it exists and accepts a no-argument call.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`import tomllib`|Load the standard TOML parser.|
|2|`config = '[project.scripts]\nreader = "reader.cli:review"'`|The module remains reader.cli. The wrapper now resolves review. Verify that it exists and accepts a no-argument call.|
|3|`table = tomllib.loads(config)`|Parse nested tables.|
|4|`entry = table["project"]["scripts"]["reader"]`|Look up the command.|
|5|`module, attr = entry.split(":", 1)`|Split once at the colon.|
|6|`print(module, attr)`|Identify module and callable.|

- `tomllib.loads`　Parse TOML text into a dictionary. Table names introduce nested keys. [↗ 156](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)
- `split`　Divide text into a list using a delimiter or whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

Split the entry point into module and object. Follow the changed right side to its definition.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/156%20%E6%B2%BF%E5%8C%85%E5%85%A5%E5%8F%A3%E8%AF%BB%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE.md) · [Contents](../SUMMARY.md) · [← 155](155%20Deployment%20and%20tail%20latency.md) · [157 →](157%20Reviewing%20an%20AI%20generated%20change.md)

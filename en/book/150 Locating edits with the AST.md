[简体中文](../../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md) · [Contents](../SUMMARY.md) · [← 149](149%20Previewing%20browser%20and%20file%20actions.md) · [151 →](151%20Binding%20approval%20to%20a%20specific%20edit.md)

Part 24 · Making automation recoverable · 150 / 158

# 150　Locating edits with the AST

Before you start · [135 Adapters and dependency injection](135%20Adapters%20and%20dependency%20injection.md) · [149 Previewing browser and file actions](149%20Previewing%20browser%20and%20file%20actions.md)

Searching for def also finds quoted examples. How can a coding assistant list only real top-level functions?

## Predict the output

[Source](../examples/150.py) · [Replay guide](../visualizations/README.md)

```python
import ast
source = "def run():\n    def check(): pass\n    return check()"
tree = ast.parse(source)
nodes = tree.body
print([(n.name, n.lineno) for n in nodes if isinstance(n, ast.FunctionDef)])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import ast`|Load syntax tree tools.|
|2|`source = "def run():\n    def check(): pass\n    return check()"`|Keep two function scopes in the source.|
|3|`tree = ast.parse(source)`|Parse a module node.|
|4|`nodes = tree.body`|Inspect immediate statements.|
|5|`print([(n.name, n.lineno) for n in nodes if isinstance(n, ast.FunctionDef)])`|Show synchronous function names and starting lines.|

**Output**

```text
[('run', 1)]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `ast.parse`　Parse source into a syntax tree without executing top-level code. [↗ 150](150%20Locating%20edits%20with%20the%20AST.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

## Why it works

ast.parse constructs a syntax tree without importing the target. Module.body gives one level and ast.walk descends. Regenerating text from an AST can lose comments. Consider LibCST for fidelity and LSP for references across files.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Which extra candidate appears under recursive traversal?　[Exercise](../exercises/150.py)

```python
import ast
source = "def run():\n    def check(): pass\n    return check()"
tree = ast.parse(source)
nodes = ast.walk(tree)
print([(n.name, n.lineno) for n in nodes if isinstance(n, ast.FunctionDef)])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-nodes = tree.body
+nodes = ast.walk(tree)
```

```text
[('run', 1), ('check', 2)]
```

The nested check becomes visible. Editing by short name alone could target the wrong scope.

`1 → 2 → 3 → 4 → 5 → 5 → 5 → 5 → 5 → 5 → 5 → 5 → 5 → 5 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import ast`|Load syntax tree tools.|
|2|`source = "def run():\n    def check(): pass\n    return check()"`|Keep two function scopes in the source.|
|3|`tree = ast.parse(source)`|Parse a module node.|
|4|`nodes = ast.walk(tree)`|The nested check becomes visible. Editing by short name alone could target the wrong scope.|
|5|`print([(n.name, n.lineno) for n in nodes if isinstance(n, ast.FunctionDef)])`|Show synchronous function names and starting lines.|

- `ast.parse`　Parse source into a syntax tree without executing top-level code. [↗ 150](150%20Locating%20edits%20with%20the%20AST.md)
- `isinstance`　Check a type or subclass relationship. [↗ 047](047%20One%20call%20different%20objects%20and%20behaviors.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

</details>

## Independent review

Recursive traversal finds nested names too. Restrict the scope before editing.

[Workshop](../appendix/studio.md) · 113 Which node identifies the edit?

---

[简体中文](../../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md) · [Contents](../SUMMARY.md) · [← 149](149%20Previewing%20browser%20and%20file%20actions.md) · [151 →](151%20Binding%20approval%20to%20a%20specific%20edit.md)

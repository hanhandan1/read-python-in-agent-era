[简体中文](../../book/071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 070](070%20Why%20a%20second%20import%20reuses%20the%20module.md) · [072 →](072%20Where%20does%20the%20next%20read%20begin.md)

Part 11 · Files, text and the standard library · 71 / 158

# 071　Reading path components with pathlib

Before you start · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md) · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

> Follow a record from a file path to bytes and then to a Python object.

```mermaid
flowchart LR
    N0["Find path"] --> N1["Read bytes"] --> N2["Decode"] --> N3["Parse"] --> N4["Summarize"]
```

A report has two extensions. Decide which part a rename should replace before touching disk. A path is a structured location. Its parent identifies a directory, its name is the last component and its suffix is just the final extension.

## Predict the output

[Source](../examples/071.py) · [Replay guide](../visualizations/README.md)

```python
from pathlib import PurePosixPath
root = PurePosixPath("notes")
path = root / "report.tar.gz"
print(path.parent, path.name)
print(path.stem, path.suffixes)
print(path.with_suffix(".md"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from pathlib import PurePosixPath`|Use platform-independent POSIX syntax.|
|2|`root = PurePosixPath("notes")`|Start a relative directory.|
|3|`path = root / "report.tar.gz"`|Join the archive name.|
|4|`print(path.parent, path.name)`|Read directory and filename.|
|5|`print(path.stem, path.suffixes)`|Compare stem and suffix list.|
|6|`print(path.with_suffix(".md"))`|Replace the last suffix.|

**Output**

```text
notes report.tar.gz
report.tar ['.tar', '.gz']
notes/report.tar.md
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `PurePosixPath`　Manipulate POSIX paths without accessing the filesystem. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `parent`　The path one level above. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `stem`　Filename without its final suffix. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `suffixes`　List filename extensions in order. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `with_suffix`　Return a path with its last suffix replaced. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)

## Why it works

PurePosixPath manipulates path components without accessing files. The stem drops only the final suffix. Each with_suffix returns a new path.

## What changes in this version?

Why does the intermediate empty suffix matter?　[Exercise](../exercises/071.py)

```python
from pathlib import PurePosixPath
root = PurePosixPath("notes")
path = root / "report.tar.gz"
print(path.parent, path.name)
print(path.stem, path.suffixes)
print(path.with_suffix("").with_suffix(".md"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -6 +6 @@
-print(path.with_suffix(".md"))
+print(path.with_suffix("").with_suffix(".md"))
```

```text
notes report.tar.gz
report.tar ['.tar', '.gz']
notes/report.md
```

It removes .gz first, leaving .tar for the next replacement. The final name becomes report.md.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from pathlib import PurePosixPath`|Use platform-independent POSIX syntax.|
|2|`root = PurePosixPath("notes")`|Start a relative directory.|
|3|`path = root / "report.tar.gz"`|Join the archive name.|
|4|`print(path.parent, path.name)`|Read directory and filename.|
|5|`print(path.stem, path.suffixes)`|Compare stem and suffix list.|
|6|`print(path.with_suffix("").with_suffix(".md"))`|It removes .gz first, leaving .tar for the next replacement. The final name becomes report.md.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `PurePosixPath`　Manipulate POSIX paths without accessing the filesystem. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `parent`　The path one level above. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `stem`　Filename without its final suffix. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `suffixes`　List filename extensions in order. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `with_suffix`　Return a path with its last suffix replaced. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)

</details>

## Independent review

Rename a double-suffix archive and check which suffixes survive.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md) · [Contents](../SUMMARY.md) · [← 070](070%20Why%20a%20second%20import%20reuses%20the%20module.md) · [072 →](072%20Where%20does%20the%20next%20read%20begin.md)

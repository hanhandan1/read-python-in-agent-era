[简体中文](../../book/128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md) · [Contents](../SUMMARY.md) · [← 127](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md) · [129 →](129%20Linux%20pipes%20and%20exit%20codes.md)

Part 19 · Running scripts on a system · 128 / 158

# 128　Linux paths and working directories

Before you start · [071 Reading path components with pathlib](071%20Reading%20path%20components%20with%20pathlib.md) · [127 Bytes in memory and files on disk](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)

Why does running a command in tests change which file opens? Draw the Linux directory tree starting at the root slash.

## Predict the output

[Source](../examples/128.py) · [Replay guide](../visualizations/README.md)

```python
import posixpath
cwd = "/repo"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import posixpath`|Use POSIX path rules on any platform.|
|2|`cwd = "/repo"`|Choose a simulated working directory.|
|3|`name = "./notes/index.txt"`|A dot denotes the current directory.|
|4|`path = posixpath.join(cwd, name)`|Join base and relative name.|
|5|`print(posixpath.normpath(path))`|Remove redundant dot components without disk access.|

**Output**

```text
/repo/notes/index.txt
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `posixpath.join`　Join POSIX components. An absolute component discards preceding components. [↗ 128](128%20Linux%20paths%20and%20working%20directories.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

A process resolves relative paths from its working directory. In a Linux shell pwd shows that directory, ls lists entries and cd changes the directory. Follow posixpath.normpath for lexical normalization. Text normalization alone misses symbolic links when checking access.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Where does the relative path point after entering tests?　[Exercise](../exercises/128.py)

```python
import posixpath
cwd = "/repo/tests"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-cwd = "/repo"
+cwd = "/repo/tests"
```

```text
/repo/tests/notes/index.txt
```

The target now includes tests. For a module-relative file explicitly choose the module directory as the base.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import posixpath`|Use POSIX path rules on any platform.|
|2|`cwd = "/repo/tests"`|The target now includes tests. For a module-relative file explicitly choose the module directory as the base.|
|3|`name = "./notes/index.txt"`|A dot denotes the current directory.|
|4|`path = posixpath.join(cwd, name)`|Join base and relative name.|
|5|`print(posixpath.normpath(path))`|Remove redundant dot components without disk access.|

- `posixpath.join`　Join POSIX components. An absolute component discards preceding components. [↗ 128](128%20Linux%20paths%20and%20working%20directories.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

Resolve the same relative path from the project root and test directory.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md) · [Contents](../SUMMARY.md) · [← 127](127%20Bytes%20in%20memory%20and%20files%20on%20disk.md) · [129 →](129%20Linux%20pipes%20and%20exit%20codes.md)

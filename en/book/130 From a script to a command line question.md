[简体中文](../../book/130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md) · [Contents](../SUMMARY.md) · [← 129](129%20Linux%20pipes%20and%20exit%20codes.md) · [131 →](131%20A%20queue%20for%20shortest%20dependency%20paths.md)

Part 19 · Running scripts on a system · 130 / 158

# 130　From a script to a command-line question

Before you start · [129 Linux pipes and exit codes](129%20Linux%20pipes%20and%20exit%20codes.md) · [029 When does a function run?](029%20When%20does%20a%20function%20run.md)

Start the coding assistant with one question. A terminal supplies a list of strings. Where do named fields come from?

## Predict the output

[Source](../examples/130.py) · [Replay guide](../visualizations/README.md)

```python
from argparse import ArgumentParser
parser = ArgumentParser()
parser.add_argument("question", nargs="?", default="entry")
args = parser.parse_args(["tests"])
files = {"entry": "main.py", "tests": "test_main.py"}
print(files.get(args.question, "unknown"))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from argparse import ArgumentParser`|Import the argument parser.|
|2|`parser = ArgumentParser()`|Create the parser.|
|3|`parser.add_argument("question", nargs="?", default="entry")`|Declare an optional positional argument.|
|4|`args = parser.parse_args(["tests"])`|Supply simulated command-line tokens.|
|5|`files = {"entry": "main.py", "tests": "test_main.py"}`|Start with a fixed lookup.|
|6|`print(files.get(args.question, "unknown"))`|Look up the field with an explicit fallback.|

**Output**

```text
test_main.py
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `ArgumentParser`　Declare CLI arguments. parse_args returns a namespace populated from matching tokens. [↗ 130](130%20From%20a%20script%20to%20a%20command%20line%20question.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

ArgumentParser consumes arguments according to declarations. Follow parse_args to a Namespace and pass question to a lookup. An explicit list keeps this test repeatable. Directly indexing sys.argv can fail when the question is absent.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Who supplies a question when none is given?　[Exercise](../exercises/130.py)

```python
from argparse import ArgumentParser
parser = ArgumentParser()
parser.add_argument("question", nargs="?", default="entry")
args = parser.parse_args([])
files = {"entry": "main.py", "tests": "test_main.py"}
print(files.get(args.question, "unknown"))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-args = parser.parse_args(["tests"])
+args = parser.parse_args([])
```

```text
main.py
```

The question mark accepts zero or one value. An empty list selects entry and the mapping supplies main.py.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`from argparse import ArgumentParser`|Import the argument parser.|
|2|`parser = ArgumentParser()`|Create the parser.|
|3|`parser.add_argument("question", nargs="?", default="entry")`|Declare an optional positional argument.|
|4|`args = parser.parse_args([])`|The question mark accepts zero or one value. An empty list selects entry and the mapping supplies main.py.|
|5|`files = {"entry": "main.py", "tests": "test_main.py"}`|Start with a fixed lookup.|
|6|`print(files.get(args.question, "unknown"))`|Look up the field with an explicit fallback.|

- `ArgumentParser`　Declare CLI arguments. parse_args returns a namespace populated from matching tokens. [↗ 130](130%20From%20a%20script%20to%20a%20command%20line%20question.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Part review

Is any child output usable as an index?

<details><summary>Suggested approach</summary>

Check the status, format and completeness before using it.

</details>

## Independent review

Compare no argument with an explicitly empty string.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md) · [Contents](../SUMMARY.md) · [← 129](129%20Linux%20pipes%20and%20exit%20codes.md) · [131 →](131%20A%20queue%20for%20shortest%20dependency%20paths.md)

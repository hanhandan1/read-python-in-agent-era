[简体中文](../../book/129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 128](128%20Linux%20paths%20and%20working%20directories.md) · [130 →](130%20From%20a%20script%20to%20a%20command%20line%20question.md)

Part 19 · Running scripts on a system · 129 / 158

# 129　Linux pipes and exit codes

Before you start · [087 Process boundaries and the GIL](087%20Process%20boundaries%20and%20the%20GIL.md) · [072 Where does the next read() begin?](072%20Where%20does%20the%20next%20read%20begin.md)

The CPU executes instructions while memory holds a process's working data. A script on disk is input. In a Linux pipeline one process feeds another. How can our assistant tell whether the producer succeeded?

## Predict the output

[Source](../examples/129.py) · [Replay guide](../visualizations/README.md)

```python
import subprocess, sys
script = "import sys; print('ready'); sys.exit(0)"
job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)
print(job.stdout.strip(), job.returncode == 0)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import subprocess, sys`|Load process tools and interpreter information.|
|2|`script = "import sys; print('ready'); sys.exit(0)"`|Keep the child program fixed.|
|3|`job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)`|Pass an argument list, wait for exit and decode both streams.|
|4|`print(job.stdout.strip(), job.returncode == 0)`|Inspect the payload and success flag separately.|

**Output**

```text
ready True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `subprocess.run`　Start a child and wait for completion. Inspect returncode separately from captured output. [↗ 129](129%20Linux%20pipes%20and%20exit%20codes.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## Why it works

The parent gets an exit status when the child ends. Follow communicate and poll in subprocess.run to separate output from status. Accepting any nonempty stdout could import a partial index. Reserve stderr for diagnostics.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

[Lab 12 · Two results from a process](../visualizations/README.md#lab12)

## What changes in this version?

Does exit code 2 erase the text?　[Exercise](../exercises/129.py)

```python
import subprocess, sys
script = "import sys; print('ready'); sys.exit(2)"
job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)
print(job.stdout.strip(), job.returncode == 0)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-script = "import sys; print('ready'); sys.exit(0)"
+script = "import sys; print('ready'); sys.exit(2)"
```

```text
ready False
```

The write came first and the buffer flushes on ordinary shutdown. The parent sees ready but accepts only zero for indexing.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`import subprocess, sys`|Load process tools and interpreter information.|
|2|`script = "import sys; print('ready'); sys.exit(2)"`|The write came first and the buffer flushes on ordinary shutdown. The parent sees ready but accepts only zero for indexing.|
|3|`job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)`|Pass an argument list, wait for exit and decode both streams.|
|4|`print(job.stdout.strip(), job.returncode == 0)`|Inspect the payload and success flag separately.|

- `subprocess.run`　Start a child and wait for completion. Inspect returncode separately from captured output. [↗ 129](129%20Linux%20pipes%20and%20exit%20codes.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

</details>

## Independent review

Return a nonzero status alongside normal text. Which signal controls the pipeline?

[Workshop](../appendix/studio.md) · 012 Does output imply a successful exit?

---

[简体中文](../../book/129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 128](128%20Linux%20paths%20and%20working%20directories.md) · [130 →](130%20From%20a%20script%20to%20a%20command%20line%20question.md)

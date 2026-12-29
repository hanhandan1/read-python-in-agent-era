[简体中文](../../book/149%20%E6%B5%8F%E8%A7%88%E5%99%A8%E6%93%8D%E4%BD%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E9%A2%84%E6%BC%94.md) · [Contents](../SUMMARY.md) · [← 148](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md) · [150 →](150%20Locating%20edits%20with%20the%20AST.md)

Part 24 · Making automation recoverable · 149 / 158

# 149　Previewing browser and file actions

> Narrow actions until a reader can verify them independently.

```mermaid
flowchart LR
    N0["Preview"] --> N1["Locate"] --> N2["Approve"] --> N3["Recover"] --> N4["Evaluate"]
```

Before you start · [128 Linux paths and working directories](128%20Linux%20paths%20and%20working%20directories.md) · [119 Following tool permissions to side effects](119%20Following%20tool%20permissions%20to%20side%20effects.md)

Two browser cards both contain a download button. How can an automation identify the intended file?

## Predict the output

[Source](../examples/149.py) · [Replay guide](../visualizations/README.md)

```python
buttons = [("report", "Download", "a.csv"), ("draft", "Download", "b.csv")]
region = "report"
hits = [f for r, name, f in buttons if name == "Download" and (region is None or r == region)]
print(hits[0] if len(hits) == 1 else "stop")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`buttons = [("report", "Download", "a.csv"), ("draft", "Download", "b.csv")]`|Model accessible controls in memory.|
|2|`region = "report"`|Select the region.|
|3|`hits = [f for r, name, f in buttons if name == "Download" and (region is None or r == region)]`|Filter by label and scope.|
|4|`print(hits[0] if len(hits) == 1 else "stop")`|Preview only a unique target.|

**Output**

```text
a.csv
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Unique locator`　Read a candidate only when exactly one exists. Refine the locator on zero or multiple matches. [↗ 149](149%20Previewing%20browser%20and%20file%20actions.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

## Why it works

Inspect page state, then narrow by region, role and accessible name. In Playwright scope get_by_role to a region. Check uniqueness before previewing a filename. Picking first can hide page changes. This fixture launches no browser and writes no files.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Why stop after removing the region filter?　[Exercise](../exercises/149.py)

```python
buttons = [("report", "Download", "a.csv"), ("draft", "Download", "b.csv")]
region = None
hits = [f for r, name, f in buttons if name == "Download" and (region is None or r == region)]
print(hits[0] if len(hits) == 1 else "stop")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-region = "report"
+region = None
```

```text
stop
```

Both buttons match. A real download also needs a controlled directory, filename and collision check.

`1 → 2 → 3 → 3 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`buttons = [("report", "Download", "a.csv"), ("draft", "Download", "b.csv")]`|Model accessible controls in memory.|
|2|`region = None`|Both buttons match. A real download also needs a controlled directory, filename and collision check.|
|3|`hits = [f for r, name, f in buttons if name == "Download" and (region is None or r == region)]`|Filter by label and scope.|
|4|`print(hits[0] if len(hits) == 1 else "stop")`|Preview only a unique target.|

- `Unique locator`　Read a candidate only when exactly one exists. Refine the locator on zero or multiple matches. [↗ 149](149%20Previewing%20browser%20and%20file%20actions.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

</details>

## Independent review

Put identical buttons in two regions. Preview only when the target is ambiguous.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/149%20%E6%B5%8F%E8%A7%88%E5%99%A8%E6%93%8D%E4%BD%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E9%A2%84%E6%BC%94.md) · [Contents](../SUMMARY.md) · [← 148](148%20Reading%20framework%20scheduling%20through%20state%20graphs.md) · [150 →](150%20Locating%20edits%20with%20the%20AST.md)

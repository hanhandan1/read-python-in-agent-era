[简体中文](../../book/157%20%E8%AE%A9%20AI%20%E6%94%B9%E5%8A%A8%E5%8F%AF%E4%BB%A5%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 156](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md) · [158 →](158%20Closing%20the%20repair%20loop.md)

Part 25 · From an interface to a tested coding assistant · 157 / 158

# 157　Reviewing an AI-generated change

Before you start · [153 Evaluation sets and false approvals](153%20Evaluation%20sets%20and%20false%20approvals.md) · [156 Following entry points in an open-source package](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

An assistant must fix one upper bound. How do we detect edits to tests or unrelated files?

## Predict the output

[Source](../examples/157.py) · [Replay guide](../visualizations/README.md)

```python
allowed = frozenset(["rule.py"])
changed = {"rule.py"}
extra = changed - allowed
passed = True
print(passed and not extra, sorted(extra))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`allowed = frozenset(["rule.py"])`|Freeze the permitted scope.|
|2|`changed = {"rule.py"}`|Model changed paths.|
|3|`extra = changed - allowed`|Compute unexpected changes.|
|4|`passed = True`|Assume an independent test report.|
|5|`print(passed and not extra, sorted(extra))`|Require both behavior and scope checks.|

**Output**

```text
True []
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `frozenset`　Create an immutable set for a fixed scope within the task. [↗ 157](157%20Reviewing%20an%20AI%20generated%20change.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

## Why it works

Specify allowed paths, a counterexample and behavior to preserve. Review set difference before running independent tests. Weaker assertions can turn a bad patch green. This check covers paths only. Inspect the diff and untracked files too.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Why block a change even if tests pass?　[Exercise](../exercises/157.py)

```python
allowed = frozenset(["rule.py"])
changed = {"rule.py", "test_rule.py"}
extra = changed - allowed
passed = True
print(passed and not extra, sorted(extra))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-changed = {"rule.py"}
+changed = {"rule.py", "test_rule.py"}
```

```text
False ['test_rule.py']
```

The protected tests also changed. Confirm an explicit reason to modify acceptance criteria before merging.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`allowed = frozenset(["rule.py"])`|Freeze the permitted scope.|
|2|`changed = {"rule.py", "test_rule.py"}`|The protected tests also changed. Confirm an explicit reason to modify acceptance criteria before merging.|
|3|`extra = changed - allowed`|Compute unexpected changes.|
|4|`passed = True`|Assume an independent test report.|
|5|`print(passed and not extra, sorted(extra))`|Require both behavior and scope checks.|

- `frozenset`　Create an immutable set for a fixed scope within the task. [↗ 157](157%20Reviewing%20an%20AI%20generated%20change.md)
- `sorted`　Return a new stable sorted list. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

</details>

## Independent review

Inspect file scope after passing tests. Add an unrelated change as a counterexample.

[Workshop](../appendix/studio.md) · 115 Which boundaries are under test?

---

[简体中文](../../book/157%20%E8%AE%A9%20AI%20%E6%94%B9%E5%8A%A8%E5%8F%AF%E4%BB%A5%E9%AA%8C%E6%94%B6.md) · [Contents](../SUMMARY.md) · [← 156](156%20Following%20entry%20points%20in%20an%20open%20source%20package.md) · [158 →](158%20Closing%20the%20repair%20loop.md)

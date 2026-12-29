[简体中文](../../book/134%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E4%BE%9D%E8%B5%96%E7%BA%A6%E6%9D%9F.md) · [Contents](../SUMMARY.md) · [← 133](133%20Binding%20tool%20arguments%20with%20inspect.md) · [135 →](135%20Adapters%20and%20dependency%20injection.md)

Part 20 · From data structures to replaceable components · 134 / 158

# 134　Environments and dependency constraints

Before you start · [067 Why does the project fail on another machine?](067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md) · [070 Why a second import reuses the module](070%20Why%20a%20second%20import%20reuses%20the%20module.md)

Two plugins set a minimum version and an exclusion. Can isolation resolve contradictory requirements inside one environment?

## Predict the output

[Source](../examples/134.py) · [Replay guide](../visualizations/README.md)

```python
versions = [(1, 9), (2, 0), (2, 1), (2, 2)]
upper = (2, 3)
valid = [v for v in versions if (2, 0) <= v < upper and v != (2, 1)]
print(max(valid, default=None))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`versions = [(1, 9), (2, 0), (2, 1), (2, 2)]`|List available versions.|
|2|`upper = (2, 3)`|Choose an exclusive ceiling.|
|3|`valid = [v for v in versions if (2, 0) <= v < upper and v != (2, 1)]`|Apply the range and exclusion together.|
|4|`print(max(valid, default=None))`|Pick the highest permitted tuple or None.|

**Output**

```text
(2, 2)
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `max(default=…)`　Provide a fallback for an empty iterable. Otherwise choose the greatest item under the ordering. [↗ 134](134%20Environments%20and%20dependency%20constraints.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `tuple`　An immutable sequence which can still refer to mutable objects. [↗ 018](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

A venv separates installations. A resolver must still intersect constraints. This model uses integer pairs only. Use python -m pip check in the target interpreter and inspect distribution versions via importlib.metadata.version. Pinning only direct dependencies leaves transitive versions open.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Which candidate survives an exclusive upper bound of 2.2?　[Exercise](../exercises/134.py)

```python
versions = [(1, 9), (2, 0), (2, 1), (2, 2)]
upper = (2, 2)
valid = [v for v in versions if (2, 0) <= v < upper and v != (2, 1)]
print(max(valid, default=None))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-upper = (2, 3)
+upper = (2, 2)
```

```text
(2, 0)
```

The bound rejects 2.2 and the exclusion removes 2.1. Only 2.0 remains. Real prereleases need a packaging-aware parser.

`1 → 2 → 3 → 3 → 3 → 3 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`versions = [(1, 9), (2, 0), (2, 1), (2, 2)]`|List available versions.|
|2|`upper = (2, 2)`|The bound rejects 2.2 and the exclusion removes 2.1. Only 2.0 remains. Real prereleases need a packaging-aware parser.|
|3|`valid = [v for v in versions if (2, 0) <= v < upper and v != (2, 1)]`|Apply the range and exclusion together.|
|4|`print(max(valid, default=None))`|Pick the highest permitted tuple or None.|

- `max(default=…)`　Provide a fallback for an empty iterable. Otherwise choose the greatest item under the ordering. [↗ 134](134%20Environments%20and%20dependency%20constraints.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `tuple`　An immutable sequence which can still refer to mutable objects. [↗ 018](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Place a version exactly at the upper bound and test whether it is included.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/134%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E4%BE%9D%E8%B5%96%E7%BA%A6%E6%9D%9F.md) · [Contents](../SUMMARY.md) · [← 133](133%20Binding%20tool%20arguments%20with%20inspect.md) · [135 →](135%20Adapters%20and%20dependency%20injection.md)

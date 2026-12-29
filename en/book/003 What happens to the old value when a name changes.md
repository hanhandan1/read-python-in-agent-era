[简体中文](../../book/003%20%E8%B5%8B%E5%80%BC%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.md) · [Contents](../SUMMARY.md) · [← 002](002%20Reading%20a%20call%20from%20its%20parentheses.md) · [004 →](004%20Why%20does%20typing%203%20give%20us%2033.md)

Part 1 · From a script to its first output · 3 / 158

# 003　What happens to the old value when a name changes?

Before you start · [001 Who reads the first line of code?](001%20Who%20reads%20the%20first%20line%20of%20code.md)

An agent goes from queued to done. Can a second name preserve the earlier status? Think of a variable as a label attached to a value. Copying a binding does not set up a formula that tracks future changes to the original name.

## Predict the output

[Source](../examples/003.py) · [Replay guide](../visualizations/README.md)

```python
state = "queued"
before = state
state = "done"
print(before, state)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`state = "queued"`|Bind state to a string.|
|2|`before = state`|Point before at that same string.|
|3|`state = "done"`|Rebind state to another string.|
|4|`print(before, state)`|Read both current bindings in argument order.|

**Output**

```text
queued done
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

Assignment evaluates the right side before binding the name on the left. Rebinding a name leaves the old string untouched.

## What changes in this version?

Which name changes in the last assignment?　[Exercise](../exercises/003.py)

```python
state = "queued"
before = state
before = "done"
print(before, state)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-state = "done"
+before = "done"
```

```text
done queued
```

Only before moves to done. The original state still says queued.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`state = "queued"`|Bind state to a string.|
|2|`before = state`|Point before at that same string.|
|3|`before = "done"`|Only before moves to done. The original state still says queued.|
|4|`print(before, state)`|Read both current bindings in argument order.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Rebind a task state after saving a snapshot. Which string does the earlier name still reference?

[Workshop](../appendix/studio.md) · 001 When do two names diverge?

---

[简体中文](../../book/003%20%E8%B5%8B%E5%80%BC%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.md) · [Contents](../SUMMARY.md) · [← 002](002%20Reading%20a%20call%20from%20its%20parentheses.md) · [004 →](004%20Why%20does%20typing%203%20give%20us%2033.md)

[简体中文](../../book/006%20%E8%84%9A%E6%9C%AC%E5%90%AF%E5%8A%A8%E5%85%A5%E5%8F%A3.md) · [Contents](../SUMMARY.md) · [← 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md) · [007 →](007%20From%20source%20code%20to%20bytecode.md)

Part 1 · From a script to its first output · 6 / 158

# 006　Where does a script start?

Before you start · [005 Tracing a tool back to its import](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

A file can be a program today and a reusable module tomorrow. Look for code that runs on both paths. A module is a unit of code that Python can load by name. The colon starts a block and indentation shows exactly how much code the condition controls.

## Predict the output

[Source](../examples/006.py) · [Replay guide](../visualizations/README.md)

```python
print("reading module")
if __name__ == "__main__":
    print("start Q&A")
print("end of block")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`print("reading module")`|Run before testing the name.|
|2|`if __name__ == "__main__":`|Compare the module name with the entry marker.|
|3|`print("start Q&A")`|Start the task only on a match.|
|4|`print("end of block")`|Resume outside the guard.|

**Output**

```text
reading module
start Q&A
end of block
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)

## Why it works

Python gives a directly executed module the name __main__. The guard protects only its indented suite. Top-level calls still run on first import.

## What changes in this version?

Does reversing the comparison silence the whole file?　[Exercise](../exercises/006.py)

```python
print("reading module")
if __name__ != "__main__":
    print("start Q&A")
print("end of block")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-if __name__ == "__main__":
+if __name__ != "__main__":
```

```text
reading module
end of block
```

Only the middle message disappears on direct execution. An ordinary import would now start the task unexpectedly.

`1 → 2 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`print("reading module")`|Run before testing the name.|
|2|`if __name__ != "__main__":`|Only the middle message disappears on direct execution. An ordinary import would now start the task unexpectedly.|
|3|`print("start Q&A")`|Start the task only on a match.|
|4|`print("end of block")`|Resume outside the guard.|

- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `!=`　Test inequality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)

</details>

## Independent review

Import the module as a plug-in. Check that the entry guard prevents a job from starting on import.

[Workshop](../appendix/studio.md) · 026 Does the entry guard run?

---

[简体中文](../../book/006%20%E8%84%9A%E6%9C%AC%E5%90%AF%E5%8A%A8%E5%85%A5%E5%8F%A3.md) · [Contents](../SUMMARY.md) · [← 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md) · [007 →](007%20From%20source%20code%20to%20bytecode.md)

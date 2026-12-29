[简体中文](../../book/004%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E4%B8%8E%E6%95%B4%E6%95%B0%E8%BD%AC%E6%8D%A2.md) · [Contents](../SUMMARY.md) · [← 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · [005 →](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

Part 1 · From a script to its first output · 4 / 158

# 004　Why does typing 3 give us 33?

Before you start · [003 What happens to the old value when a name changes?](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

Input often arrives as text. The character 3 looks just like a number until you add it to itself. Even when a person enters digits, input returns text. Look at the operands on both sides of the plus sign before deciding what the operator means.

## Predict the output

[Source](../examples/004.py) · [Replay guide](../visualizations/README.md)

```python
raw = "3"
count = int(raw)
print(raw + raw)
print(count + count)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "3"`|Quotes make raw a string.|
|2|`count = int(raw)`|Parse decimal digits into an integer.|
|3|`print(raw + raw)`|Join the original spelling twice.|
|4|`print(count + count)`|Add the two numeric values.|

**Output**

```text
33
6
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)

## Why it works

A pair of strings concatenates. Integers add numerically. Convert at the input boundary and handle invalid digits there.

## What changes in this version?

What becomes of the leading zero?　[Exercise](../exercises/004.py)

```python
raw = "03"
count = int(raw)
print(raw + raw)
print(count + count)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-raw = "3"
+raw = "03"
```

```text
0303
6
```

The strings retain both zeros in 0303. The integer has value 3 either way, so the sum stays 6.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "03"`|The strings retain both zeros in 0303. The integer has value 3 either way, so the sum stays 6.|
|2|`count = int(raw)`|Parse decimal digits into an integer.|
|3|`print(raw + raw)`|Join the original spelling twice.|
|4|`print(count + count)`|Add the two numeric values.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)

</details>

## Independent review

A page number can be numeric. A ticket ID may need its leading zero. Decide before converting either.

[Workshop](../appendix/studio.md) · 019 What does plus mean for strings and numbers?

---

[简体中文](../../book/004%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E4%B8%8E%E6%95%B4%E6%95%B0%E8%BD%AC%E6%8D%A2.md) · [Contents](../SUMMARY.md) · [← 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md) · [005 →](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

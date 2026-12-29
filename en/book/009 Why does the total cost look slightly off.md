[简体中文](../../book/009%20%E6%B5%AE%E7%82%B9%E6%95%B0%E7%B2%BE%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 008](008%20Where%20did%20the%20last%20batch%20go.md) · [010 →](010%20How%20many%20lines%20are%20in%20the%20log.md)

Part 2 · Values, types and truth · 9 / 158

# 009　Why does the total cost look slightly off?

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md)

Two small charges should add up to thirty cents. Why might a direct comparison disagree? A float stores a finite approximation to many decimal values. The short decimal displayed on screen can hide the distinction between nearby stored numbers.

## Predict the output

[Source](../examples/009.py) · [Replay guide](../visualizations/README.md)

```python
amount = 0.1 + 0.2
cents = 10 + 20
print(amount, cents)
print(amount == 0.3)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`amount = 0.1 + 0.2`|Add two approximate values.|
|2|`cents = 10 + 20`|Add integer minor units.|
|3|`print(amount, cents)`|Compare the displayed totals.|
|4|`print(amount == 0.3)`|Test exact equality with the literal.|

**Output**

```text
0.30000000000000004 30
False
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

Many decimal fractions lack an exact binary floating-point representation. Integer cents avoid this rounding step. Use a tolerance for measurements when the domain allows it.

## What changes in this version?

Does assigning 0.3 directly make it exact?　[Exercise](../exercises/009.py)

```python
amount = 0.3
cents = 10 + 20
print(amount, cents)
print(amount == 0.3)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-amount = 0.1 + 0.2
+amount = 0.3
```

```text
0.3 30
True
```

It compares equal to the same literal because both round the same way. That does not make the underlying fraction exact.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`amount = 0.3`|It compares equal to the same literal because both round the same way. That does not make the underlying fraction exact.|
|2|`cents = 10 + 20`|Add integer minor units.|
|3|`print(amount, cents)`|Compare the displayed totals.|
|4|`print(amount == 0.3)`|Test exact equality with the literal.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Check billing in minor currency units. Printing 0.30 does not establish exact equality of two floats.

[Workshop](../appendix/studio.md) · 021 Where does rounding occur?

---

[简体中文](../../book/009%20%E6%B5%AE%E7%82%B9%E6%95%B0%E7%B2%BE%E5%BA%A6.md) · [Contents](../SUMMARY.md) · [← 008](008%20Where%20did%20the%20last%20batch%20go.md) · [010 →](010%20How%20many%20lines%20are%20in%20the%20log.md)

[简体中文](../../book/008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md) · [Contents](../SUMMARY.md) · [← 007](007%20From%20source%20code%20to%20bytecode.md) · [009 →](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

Part 2 · Values, types and truth · 8 / 158

# 008　Where did the last batch go?

Before you start · [004 Why does typing 3 give us 33?](004%20Why%20does%20typing%203%20give%20us%2033.md)

> Try putting the same character inside and outside quotes. How does that change the calculation?

```mermaid
flowchart LR
    N0["Read input"] --> N1["Identify type"] --> N2["Convert or compute"] --> N3["Test truth"] --> N4["Choose a result"]
```

A worker takes batches of five. Count complete batches and leftovers separately. The slash produces a quotient. A double slash rounds the quotient down. The percent sign gives the remainder. This is the difference between counting full boxes and counting boxes you must order.

## Predict the output

[Source](../examples/008.py) · [Replay guide](../visualizations/README.md)

```python
total = 17
size = 5
full = total // size
rest = total % size
print(total / size, full, rest)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`total = 17`|Set the workload.|
|2|`size = 5`|Choose a nonzero capacity.|
|3|`full = total // size`|Floor the quotient.|
|4|`rest = total % size`|Keep the remainder.|
|5|`print(total / size, full, rest)`|Compare all three operations.|

**Output**

```text
3.4 3 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `//`　Divide and round the quotient down. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `%`　Compute a remainder paired with floor division. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

For positive sizes, full times size plus rest reconstructs the original count. A nonzero remainder needs another batch.

## What changes in this version?

What if the total divides evenly?　[Exercise](../exercises/008.py)

```python
total = 20
size = 5
full = total // size
rest = total % size
print(total / size, full, rest)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-total = 17
+total = 20
```

```text
4.0 4 0
```

Twenty items fill four batches. Ordinary division still produces a float, but the remainder vanishes.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`total = 20`|Twenty items fill four batches. Ordinary division still produces a float, but the remainder vanishes.|
|2|`size = 5`|Choose a nonzero capacity.|
|3|`full = total // size`|Floor the quotient.|
|4|`rest = total % size`|Keep the remainder.|
|5|`print(total / size, full, rest)`|Compare all three operations.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `//`　Divide and round the quotient down. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `%`　Compute a remainder paired with floor division. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Test zero, one, a full batch and one extra item. When would unconditional rounding up send an empty request?

[Workshop](../appendix/studio.md) · 020 How many jobs are left in the last batch?

---

[简体中文](../../book/008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md) · [Contents](../SUMMARY.md) · [← 007](007%20From%20source%20code%20to%20bytecode.md) · [009 →](009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

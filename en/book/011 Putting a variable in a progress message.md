[简体中文](../../book/011%20f-string%20%E6%A0%BC%E5%BC%8F%E5%8C%96.md) · [Contents](../SUMMARY.md) · [← 010](010%20How%20many%20lines%20are%20in%20the%20log.md) · [012 →](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

Part 2 · Values, types and truth · 11 / 158

# 011　Putting a variable in a progress message

Before you start · [010 How many lines are in the log?](010%20How%20many%20lines%20are%20in%20the%20log.md) · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md)

A task monitor wants a rounded percentage while later calculations need the full ratio. The f before a quote allows expressions in braces. A colon inside a field separates the expression from its display format. Formatting creates a new string.

## Predict the output

[Source](../examples/011.py) · [Replay guide](../visualizations/README.md)

```python
done = 2
total = 3
ratio = done / total
line = f"Done {done}/{total}, progress {ratio:.1%}"
print(line, ratio)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`done = 2`|Record completed tasks.|
|2|`total = 3`|Set the total.|
|3|`ratio = done / total`|Compute the fraction.|
|4|`line = f"Done {done}/{total}, progress {ratio:.1%}"`|Interpolate counts and format a percentage to one decimal place.|
|5|`print(line, ratio)`|Compare the message with the stored value.|

**Output**

```text
Done 2/3, progress 66.7% 0.6666666666666666
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

Braces evaluate expressions. The format after the colon affects the rendered text only. Percent formatting scales by a hundred and adds the sign.

## What changes in this version?

What will .3f display?　[Exercise](../exercises/011.py)

```python
done = 2
total = 3
ratio = done / total
line = f"Done {done}/{total}, progress {ratio:.3f}"
print(line, ratio)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-line = f"Done {done}/{total}, progress {ratio:.1%}"
+line = f"Done {done}/{total}, progress {ratio:.3f}"
```

```text
Done 2/3, progress 0.667 0.6666666666666666
```

Fixed-point formatting gives 0.667. The ratio printed beside the message still retains its original precision.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`done = 2`|Record completed tasks.|
|2|`total = 3`|Set the total.|
|3|`ratio = done / total`|Compute the fraction.|
|4|`line = f"Done {done}/{total}, progress {ratio:.3f}"`|Fixed-point formatting gives 0.667. The ratio printed beside the message still retains its original precision.|
|5|`print(line, ratio)`|Compare the message with the stored value.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `f-string`　Evaluate expressions inside braces and format their values. [↗ 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

If formatting turns 0.35 into 35%, what would an extra multiplication do? Check the stored unit.

[Workshop](../appendix/studio.md) · 023 When does the expression turn into text?

---

[简体中文](../../book/011%20f-string%20%E6%A0%BC%E5%BC%8F%E5%8C%96.md) · [Contents](../SUMMARY.md) · [← 010](010%20How%20many%20lines%20are%20in%20the%20log.md) · [012 →](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

[简体中文](../../book/030%20%E4%BD%8D%E7%BD%AE%E5%8F%82%E6%95%B0%E4%B8%8E%E5%85%B3%E9%94%AE%E5%AD%97%E5%8F%82%E6%95%B0.md) · [Contents](../SUMMARY.md) · [← 029](029%20When%20does%20a%20function%20run.md) · [031 →](031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md)

Part 5 · From arguments to return values · 30 / 158

# 030　Matching positional and keyword arguments

Before you start · [029 When does a function run?](029%20When%20does%20a%20function%20run.md) · [015 Reading slices with two boundaries](015%20Reading%20slices%20with%20two%20boundaries.md)

Read a preview signature from left to right. Two markers restrict how arguments arrive. A positional argument takes its meaning from its place in the call. A keyword argument states the destination parameter. Supplying one parameter twice is an error.

## Predict the output

[Source](../examples/030.py) · [Replay guide](../visualizations/README.md)

```python
def preview(text, /, width=4, *, suffix="…"):
    if len(text) <= width:
        return text
    return text[:width] + suffix
print(preview("Manual", suffix="~"))
print(preview("Manual", 2))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def preview(text, /, width=4, *, suffix="…"):`|Declare the calling rules and defaults.|
|2|`if len(text) <= width:`|Check whether the whole title fits.|
|3|`return text`|Return it unchanged if it fits.|
|4|`return text[:width] + suffix`|Otherwise attach the suffix after slicing.|
|5|`print(preview("Manual", suffix="~"))`|Override only the suffix.|
|6|`print(preview("Manual", 2))`|Override width by position.|

**Output**

```text
Manu~
Ma…
```

<details><summary>Main-thread line events</summary>

`1 → 5 → 2 → 4 → 6 → 2 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Before the slash, text is positional only. Width accepts either form. After the star, suffix needs its name. Defaults apply only to omitted arguments.

## What changes in this version?

Does a six-character title still get a suffix at width six?　[Exercise](../exercises/030.py)

```python
def preview(text, /, width=4, *, suffix="…"):
    if len(text) <= width:
        return text
    return text[:width] + suffix
print(preview("Manual", width=6, suffix="~"))
print(preview("Manual", 2))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-print(preview("Manual", suffix="~"))
+print(preview("Manual", width=6, suffix="~"))
```

```text
Manual
Ma…
```

The inclusive test returns Manual unchanged. The other call still cuts at two characters.

`1 → 5 → 2 → 3 → 6 → 2 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`def preview(text, /, width=4, *, suffix="…"):`|Declare the calling rules and defaults.|
|2|`if len(text) <= width:`|Check whether the whole title fits.|
|3|`return text`|Return it unchanged if it fits.|
|4|`return text[:width] + suffix`|Otherwise attach the suffix after slicing.|
|5|`print(preview("Manual", width=6, suffix="~"))`|The inclusive test returns Manual unchanged. The other call still cuts at two characters.|
|6|`print(preview("Manual", 2))`|Override width by position.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `/`　True division. In a signature it ends positional-only parameters. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `+`　Add numbers or concatenate compatible sequences. [↗ 008](008%20Where%20did%20the%20last%20batch%20go.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Review whether width includes the suffix and test a short input. Keyword names should clarify units.

[Workshop](../appendix/studio.md) · 046 Which value binds to each parameter?

---

[简体中文](../../book/030%20%E4%BD%8D%E7%BD%AE%E5%8F%82%E6%95%B0%E4%B8%8E%E5%85%B3%E9%94%AE%E5%AD%97%E5%8F%82%E6%95%B0.md) · [Contents](../SUMMARY.md) · [← 029](029%20When%20does%20a%20function%20run.md) · [031 →](031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md)

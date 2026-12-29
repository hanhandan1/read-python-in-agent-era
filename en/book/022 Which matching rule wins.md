[简体中文](../../book/022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md) · [Contents](../SUMMARY.md) · [← 021](021%20Why%20did%20the%20backup%20change%20too.md) · [023 →](023%20Tracking%20a%20growing%20list%20of%20results.md)

Part 4 · Conditions, loops and exceptions · 22 / 158

# 022　Which matching rule wins?

Before you start · [013 How a default turns zero retries into three](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · [016 Splitting and rejoining a configuration line](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

> Trace every early exit. Which inputs skip the next line?

```mermaid
flowchart LR
    N0["Read an item"] --> N1["Test condition"] --> N2["Process or skip"] --> N3["Handle errors"] --> N4["Release resources"]
```

Three spaces are both blank after trimming and longer than the limit. Which warning wins? Read a condition and its indented body together. An elif is considered only if earlier conditions in the chain failed. An else needs no condition of its own.

## Predict the output

[Source](../examples/022.py) · [Replay guide](../visualizations/README.md)

```python
text = "   "
limit = 2
if not text.strip():
    reason = "Enter some text"
elif len(text) > limit:
    reason = "Shorten the text"
else:
    reason = "ready to submit"
print(reason)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`text = "   "`|Supply spaces only.|
|2|`limit = 2`|Allow two characters.|
|3|`if not text.strip():`|Test the trimmed string.|
|4|`reason = "Enter some text"`|Choose the missing-text message.|
|5|`elif len(text) > limit:`|Check raw length only if the first test failed.|
|6|`reason = "Shorten the text"`|Explain excessive length.|
|7|`else:`|Handle all remaining cases.|
|8|`reason = "ready to submit"`|Accept the text.|
|9|`print(reason)`|Display the winning reason.|

**Output**

```text
Enter some text
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `elif`　Test another condition after earlier tests failed. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

An if chain stops at the first match. Two separate tests may both write to the same variable, and else belongs to the second test.

## What changes in this version?

Which diagnosis survives with two independent tests?　[Exercise](../exercises/022.py)

```python
text = "   "
limit = 2
if not text.strip():
    reason = "Enter some text"
if len(text) > limit:
    reason = "Shorten the text"
else:
    reason = "ready to submit"
print(reason)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-elif len(text) > limit:
+if len(text) > limit:
```

```text
Shorten the text
```

The first test still detects blank input. The second measures the untrimmed length and overwrites the reason.

`1 → 2 → 3 → 4 → 5 → 6 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`text = "   "`|Supply spaces only.|
|2|`limit = 2`|Allow two characters.|
|3|`if not text.strip():`|Test the trimmed string.|
|4|`reason = "Enter some text"`|Choose the missing-text message.|
|5|`if len(text) > limit:`|The first test still detects blank input. The second measures the untrimmed length and overwrites the reason.|
|6|`reason = "Shorten the text"`|Explain excessive length.|
|7|`else:`|Handle all remaining cases.|
|8|`reason = "ready to submit"`|Accept the text.|
|9|`print(reason)`|Display the winning reason.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `not`　Invert a truth test. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Create a message matching both rules. Can a second if overwrite the earlier decision?

[Workshop](../appendix/studio.md) · 028 Which branch wins?

---

[简体中文](../../book/022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md) · [Contents](../SUMMARY.md) · [← 021](021%20Why%20did%20the%20backup%20change%20too.md) · [023 →](023%20Tracking%20a%20growing%20list%20of%20results.md)

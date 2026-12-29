[简体中文](../../book/027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md) · [Contents](../SUMMARY.md) · [← 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md) · [028 →](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

Part 4 · Conditions, loops and exceptions · 27 / 158

# 027　How exceptions change control flow

Before you start · [004 Why does typing 3 give us 33?](004%20Why%20does%20typing%203%20give%20us%2033.md) · [022 Which matching rule wins?](022%20Which%20matching%20rule%20wins.md)

The user supplies a delay as text. Can the parser tell whether it is a reasonable delay? When an operation raises an exception, the rest of the protected block is skipped. Python searches for a compatible handler. Trying to read an unassigned result can then cause a second error.

## Predict the output

[Source](../examples/027.py) · [Replay guide](../visualizations/README.md)

```python
raw = "wait"
try:
    seconds = int(raw)
except ValueError:
    print("Enter whole seconds")
else:
    print("read", seconds)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "wait"`|Supply a word instead of digits.|
|2|`try:`|Start the protected operation.|
|3|`seconds = int(raw)`|Try decimal conversion.|
|4|`except ValueError:`|Handle just the expected error.|
|5|`print("Enter whole seconds")`|Explain the input format.|
|6|`else:`|Continue only on success.|
|7|`print("read", seconds)`|Report the parsed number.|

**Output**

```text
Enter whole seconds
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

Catch the conversion error close to int. The else suite runs after a successful try. Range validation is a separate step.

## What changes in this version?

Will a negative delay be rejected?　[Exercise](../exercises/027.py)

```python
raw = "-5"
try:
    seconds = int(raw)
except ValueError:
    print("Enter whole seconds")
else:
    print("read", seconds)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-raw = "wait"
+raw = "-5"
```

```text
read -5
```

The minus sign is valid integer syntax. Conversion succeeds and the success branch reports a negative value.

`1 → 2 → 3 → 7`

|Line|Source|What happens|
|---:|---|---|
|1|`raw = "-5"`|The minus sign is valid integer syntax. Conversion succeeds and the success branch reports a negative value.|
|2|`try:`|Start the protected operation.|
|3|`seconds = int(raw)`|Try decimal conversion.|
|4|`except ValueError:`|Handle just the expected error.|
|5|`print("Enter whole seconds")`|Explain the input format.|
|6|`else:`|Continue only on success.|
|7|`print("read", seconds)`|Report the parsed number.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `try`　Protect statements that may raise an exception. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `except`　Match an exception and handle it. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `ValueError`　An operation received an unacceptable value. [↗ 027](027%20How%20exceptions%20change%20control%20flow.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Malformed numbers and negative numbers are different. Validate the domain after parsing.

[Workshop](../appendix/studio.md) · 031 Which line does the exception skip?

---

[简体中文](../../book/027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md) · [Contents](../SUMMARY.md) · [← 026](026%20Skip%20one%20item%20or%20stop%20the%20search.md) · [028 →](028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

[简体中文](../../book/042%20match%20%E6%A8%A1%E5%BC%8F%E5%8C%B9%E9%85%8D.md) · [Contents](../SUMMARY.md) · [← 041](041%20What%20does%20the%20walrus%20operator%20save.md) · [043 →](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

Part 6 · Unpacking compact expressions · 42 / 158

# 042　Matching the shape of a message

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [022 Which matching rule wins?](022%20Which%20matching%20rule%20wins.md)

A tool event carries extra metadata. Read a pattern as required structure followed by a condition. A pattern describes a shape to recognize. A quoted string in a mapping pattern is a literal. An unquoted capture name receives part of the matched value.

## Predict the output

[Source](../examples/042.py) · [Replay guide](../visualizations/README.md)

```python
event = {"kind": "tool", "name": "retrieve", "count": 2, "id": 7}
match event:
    case {"kind": "tool", "name": name, "count": n} if n > 0:
        print(name, "hits", n)
    case {"kind": "tool", "count": 0}:
        print("no hits")
    case _:
        print("check message")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`event = {"kind": "tool", "name": "retrieve", "count": 2, "id": 7}`|Include an extra identifier.|
|2|`match event:`|Examine one event.|
|3|`case {"kind": "tool", "name": name, "count": n} if n > 0:`|Bind name and count and test positivity.|
|4|`print(name, "hits", n)`|Report positive hits.|
|5|`case {"kind": "tool", "count": 0}:`|Check for a literal zero.|
|6|`print("no hits")`|Explain the empty result.|
|7|`case _:`|Catch other shapes.|
|8|`print("check message")`|Ask for inspection.|

**Output**

```text
retrieve hits 2
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `match`　Select a branch by structural pattern. [↗ 042](042%20Matching%20the%20shape%20of%20a%20message.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `case`　Specify a pattern and optional guard. [↗ 042](042%20Matching%20the%20shape%20of%20a%20message.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Mapping patterns allow extra keys. A matching pattern binds names before the guard runs. Only the first successful case executes.

## What changes in this version?

Where does a zero count go?　[Exercise](../exercises/042.py)

```python
event = {"kind": "tool", "name": "retrieve", "count": 0, "id": 7}
match event:
    case {"kind": "tool", "name": name, "count": n} if n > 0:
        print(name, "hits", n)
    case {"kind": "tool", "count": 0}:
        print("no hits")
    case _:
        print("check message")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-event = {"kind": "tool", "name": "retrieve", "count": 2, "id": 7}
+event = {"kind": "tool", "name": "retrieve", "count": 0, "id": 7}
```

```text
no hits
```

The first guard fails even though the shape matches. The literal zero in the second case accepts it.

`1 → 2 → 3 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`event = {"kind": "tool", "name": "retrieve", "count": 0, "id": 7}`|The first guard fails even though the shape matches. The literal zero in the second case accepts it.|
|2|`match event:`|Examine one event.|
|3|`case {"kind": "tool", "name": name, "count": n} if n > 0:`|Bind name and count and test positivity.|
|4|`print(name, "hits", n)`|Report positive hits.|
|5|`case {"kind": "tool", "count": 0}:`|Check for a literal zero.|
|6|`print("no hits")`|Explain the empty result.|
|7|`case _:`|Catch other shapes.|
|8|`print("check message")`|Ask for inspection.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `match`　Select a branch by structural pattern. [↗ 042](042%20Matching%20the%20shape%20of%20a%20message.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `case`　Specify a pattern and optional guard. [↗ 042](042%20Matching%20the%20shape%20of%20a%20message.md)
- `if`　Choose a branch or filter a comprehension. [↗ 022](022%20Which%20matching%20rule%20wins.md)
- `>`　Require a larger value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Does the left expression run for filtered items?

<details><summary>Suggested approach</summary>

In a simple filtered comprehension the filter runs before the expression. Rejected items never reach it.

</details>

## Independent review

Correct shape does not guarantee a valid quantity. Exercise the guard with zero and negative numbers.

[Workshop](../appendix/studio.md) · 033 Which message pattern matches?

---

[简体中文](../../book/042%20match%20%E6%A8%A1%E5%BC%8F%E5%8C%B9%E9%85%8D.md) · [Contents](../SUMMARY.md) · [← 041](041%20What%20does%20the%20walrus%20operator%20save.md) · [043 →](043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

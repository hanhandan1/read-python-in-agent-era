[简体中文](../../book/034%20%E9%97%AD%E5%8C%85%E4%B8%8E%20nonlocal.md) · [Contents](../SUMMARY.md) · [← 033](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md) · [035 →](035%20Following%20recursion%20through%20the%20call%20stack.md)

Part 5 · From arguments to return values · 34 / 158

# 034　How a closure remembers the last call

Before you start · [033 What does a name mean inside a function?](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

A counter factory finishes, yet the next call remembers a number. Follow the returned function. An inner function can outlive the call that created it. Watch what happens to the enclosed variable when the control stack returns to the caller.

## Predict the output

[Source](../examples/034.py) · [Replay guide](../visualizations/README.md)

```python
def make_counter():
    count = 0
    def tick():
        nonlocal count
        count += 1
        return count
    return tick
a = make_counter()
b = make_counter()
print(a(), a(), b())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`def make_counter():`|Define the factory.|
|2|`count = 0`|Initialize one captured counter.|
|3|`def tick():`|Define the operation to return.|
|4|`nonlocal count`|Select the enclosing binding.|
|5|`count += 1`|Increment it.|
|6|`return count`|Return the new count.|
|7|`return tick`|Hand back the function without calling it.|
|8|`a = make_counter()`|Create one counter.|
|9|`b = make_counter()`|Create another independent counter.|
|10|`print(a(), a(), b())`|Evaluate the calls from left to right.|

**Output**

```text
1 2 1
```

<details><summary>Main-thread line events</summary>

`1 → 8 → 2 → 3 → 7 → 9 → 2 → 3 → 7 → 10 → 5 → 6 → 5 → 6 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `nonlocal`　Rebind an existing name in an enclosing function. [↗ 034](034%20How%20a%20closure%20remembers%20the%20last%20call.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

A closure retains access to its enclosing binding. nonlocal lets tick update that binding. Each factory call creates a separate cell.

## What changes in this version?

Does assigning b from a create another counter?　[Exercise](../exercises/034.py)

```python
def make_counter():
    count = 0
    def tick():
        nonlocal count
        count += 1
        return count
    return tick
a = make_counter()
b = a
print(a(), a(), b())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -9 +9 @@
-b = make_counter()
+b = a
```

```text
1 2 3
```

It creates another reference to the same closure. Calls advance one sequence through three.

`1 → 8 → 2 → 3 → 7 → 9 → 10 → 5 → 6 → 5 → 6 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`def make_counter():`|Define the factory.|
|2|`count = 0`|Initialize one captured counter.|
|3|`def tick():`|Define the operation to return.|
|4|`nonlocal count`|Select the enclosing binding.|
|5|`count += 1`|Increment it.|
|6|`return count`|Return the new count.|
|7|`return tick`|Hand back the function without calling it.|
|8|`a = make_counter()`|Create one counter.|
|9|`b = a`|It creates another reference to the same closure. Calls advance one sequence through three.|
|10|`print(a(), a(), b())`|Evaluate the calls from left to right.|

- `def`　Define a function and bind its name. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `nonlocal`　Rebind an existing name in an enclosing function. [↗ 034](034%20How%20a%20closure%20remembers%20the%20last%20call.md)
- `+=`　Add and assign, possibly mutating a mutable target. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Give each user a counter. Compare aliasing a function with calling its factory twice.

[Workshop](../appendix/studio.md) · 048 What survives in the closure?

---

[简体中文](../../book/034%20%E9%97%AD%E5%8C%85%E4%B8%8E%20nonlocal.md) · [Contents](../SUMMARY.md) · [← 033](033%20What%20does%20a%20name%20mean%20inside%20a%20function.md) · [035 →](035%20Following%20recursion%20through%20the%20call%20stack.md)

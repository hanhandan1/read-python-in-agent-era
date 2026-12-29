[简体中文](../../book/012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md) · [Contents](../SUMMARY.md) · [← 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md) · [013 →](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

Part 2 · Values, types and truth · 12 / 158

# 012　Will a request at the limit pass?

Before you start · [008 Where did the last batch go?](008%20Where%20did%20the%20last%20batch%20go.md)

A service accepts positive requests up to a limit. Test the exact boundary first. A comparison produces a Boolean value such as True or False for these numbers. The smaller-than sign with an equals sign includes the endpoint.

## Predict the output

[Source](../examples/012.py) · [Replay guide](../visualizations/README.md)

```python
limit = 8
requested = 8
allowed = 0 < requested <= limit
print("allowed", allowed)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`limit = 8`|Set the maximum.|
|2|`requested = 8`|Ask for exactly that amount.|
|3|`allowed = 0 < requested <= limit`|Exclude zero but include the limit.|
|4|`print("allowed", allowed)`|Print the decision.|

**Output**

```text
allowed True
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `<=`　Include the upper endpoint. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

A chained comparison checks both adjacent relations and evaluates the middle expression once. A failed first comparison skips the second.

## What changes in this version?

Who loses access under a strict upper bound?　[Exercise](../exercises/012.py)

```python
limit = 8
requested = 8
allowed = 0 < requested < limit
print("allowed", allowed)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-allowed = 0 < requested <= limit
+allowed = 0 < requested < limit
```

```text
allowed False
```

A request for exactly eight now fails. Smaller positive requests still pass.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`limit = 8`|Set the maximum.|
|2|`requested = 8`|Ask for exactly that amount.|
|3|`allowed = 0 < requested < limit`|A request for exactly eight now fails. Smaller positive requests still pass.|
|4|`print("allowed", allowed)`|Print the decision.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `<`　Require a smaller value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

Replay a request exactly at quota. A strict inequality can reject the last permitted attempt.

[Workshop](../appendix/studio.md) · 027 Is the boundary included?

---

[简体中文](../../book/012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md) · [Contents](../SUMMARY.md) · [← 011](011%20Putting%20a%20variable%20in%20a%20progress%20message.md) · [013 →](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

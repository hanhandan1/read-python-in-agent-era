[简体中文](../../book/007%20%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 006](006%20Where%20does%20a%20script%20start.md) · [008 →](008%20Where%20did%20the%20last%20batch%20go.md)

Part 1 · From a script to its first output · 7 / 158

# 007　From source code to bytecode

Before you start · [006 Where does a script start?](006%20Where%20does%20a%20script%20start.md)

Can Python prepare a bill before it knows the price? Separate compiling an expression from evaluating it. A compiler translates source into a form an interpreter can execute. Bytecode instructions belong to a particular interpreter implementation. A code object also stores names and constants.

## Predict the output

[Source](../examples/007.py) · [Replay guide](../visualizations/README.md)

```python
source = "price * count"
unit = compile(source, "bill.py", "eval")
print(unit.co_names)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`source = "price * count"`|Store expression text.|
|2|`unit = compile(source, "bill.py", "eval")`|Use a diagnostic filename and eval mode for one expression.|
|3|`print(unit.co_names)`|Inspect the tuple of names referenced by this code.|

**Output**

```text
('price', 'count')
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `compile`　Build a code object from source, a filename and a compilation mode. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `co_names`　Names referenced by a code object. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)

## Why it works

compile produces a code object with instructions and metadata. Names can be recorded without looking up their values. Use dis to inspect instructions locally, since their spelling varies by version.

## What changes in this version?

Does a literal need a name lookup?　[Exercise](../exercises/007.py)

```python
source = "price * 2"
unit = compile(source, "bill.py", "eval")
print(unit.co_names)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-source = "price * count"
+source = "price * 2"
```

```text
('price',)
```

Only price remains in co_names. The literal 2 is a constant. No multiplication has run.

`1 → 2 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`source = "price * 2"`|Only price remains in co_names. The literal 2 is a constant. No multiplication has run.|
|2|`unit = compile(source, "bill.py", "eval")`|Use a diagnostic filename and eval mode for one expression.|
|3|`print(unit.co_names)`|Inspect the tuple of names referenced by this code.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `compile`　Build a code object from source, a filename and a compilation mode. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `co_names`　Names referenced by a code object. [↗ 007](007%20From%20source%20code%20to%20bytecode.md)

</details>

## Part review

The terminal says saved. Where do you look next?

<details><summary>Suggested approach</summary>

Find the write operation, destination and failure path. A message alone proves no data reached disk.

</details>

## Independent review

Compare names in the two billing expressions. Which configuration does a constant multiplier silently ignore?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/007%20%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 006](006%20Where%20does%20a%20script%20start.md) · [008 →](008%20Where%20did%20the%20last%20batch%20go.md)

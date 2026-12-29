[简体中文](../../book/069%20%E9%85%8D%E7%BD%AE%E5%90%88%E5%B9%B6%E4%B8%8E%E4%BC%98%E5%85%88%E7%BA%A7.md) · [Contents](../SUMMARY.md) · [← 068](068%20Why%20is%20the%20string%20false%20truthy.md) · [070 →](070%20Why%20a%20second%20import%20reuses%20the%20module.md)

Part 10 · Modules, entry points and configuration · 69 / 158

# 069　Which configuration takes precedence?

Before you start · [021 Why did the backup change too?](021%20Why%20did%20the%20backup%20change%20too.md) · [064 Which name does import introduce?](064%20Which%20name%20does%20import%20introduce.md)

Defaults, local settings and command-line flags compete. Trace one scalar and one nested mapping. Precedence is a policy. Read sources in merge order and note whether a repeated nested key is replaced as a unit or combined field by field.

## Predict the output

[Source](../examples/069.py) · [Replay guide](../visualizations/README.md)

```python
defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}
local = {"timeout": 15, "log": {"level": "DEBUG"}}
cli = {"timeout": 5}
config = defaults | local | cli
print(config["timeout"], config["log"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}`|Set base options.|
|2|`local = {"timeout": 15, "log": {"level": "DEBUG"}}`|Override timeout and log.|
|3|`cli = {"timeout": 5}`|Specify a command-line value.|
|4|`config = defaults \| local \| cli`|Merge in precedence order.|
|5|`print(config["timeout"], config["log"])`|Inspect both kinds of setting.|

**Output**

```text
5 {'level': 'DEBUG'}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

## Why it works

Dictionary union keeps the rightmost value for each repeated key. It replaces the entire log mapping, losing the inherited filename.

## What changes in this version?

What changes if local settings come last?　[Exercise](../exercises/069.py)

```python
defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}
local = {"timeout": 15, "log": {"level": "DEBUG"}}
cli = {"timeout": 5}
config = defaults | cli | local
print(config["timeout"], config["log"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-config = defaults | local | cli
+config = defaults | cli | local
```

```text
15 {'level': 'DEBUG'}
```

The timeout becomes fifteen. The local log mapping still contains just the level.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`defaults = {"timeout": 30, "log": {"level": "INFO", "file": "a.log"}}`|Set base options.|
|2|`local = {"timeout": 15, "log": {"level": "DEBUG"}}`|Override timeout and log.|
|3|`cli = {"timeout": 5}`|Specify a command-line value.|
|4|`config = defaults \| cli \| local`|The timeout becomes fifteen. The local log mapping still contains just the level.|
|5|`print(config["timeout"], config["log"])`|Inspect both kinds of setting.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)

</details>

## Independent review

Let three configuration sources compete for one key. Assert the winner.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/069%20%E9%85%8D%E7%BD%AE%E5%90%88%E5%B9%B6%E4%B8%8E%E4%BC%98%E5%85%88%E7%BA%A7.md) · [Contents](../SUMMARY.md) · [← 068](068%20Why%20is%20the%20string%20false%20truthy.md) · [070 →](070%20Why%20a%20second%20import%20reuses%20the%20module.md)

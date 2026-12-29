[简体中文](../../book/114%20%E9%85%8D%E7%BD%AE%E8%A6%86%E7%9B%96%E4%B8%8E%E5%88%86%E6%94%AF%E6%8E%92%E6%9F%A5.md) · [Contents](../SUMMARY.md) · [← 113](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md) · [115 →](115%20Finding%20the%20error%20in%20a%20traceback.md)

Part 17 · Reviewing changes and testing fixes · 114 / 158

# 114　Why did the same function take a different branch?

Before you start · [069 Which configuration takes precedence?](069%20Which%20configuration%20takes%20precedence.md) · [113 Following calls from entry point to data source](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

The same renderer sometimes produces a detailed report and sometimes a brief one. Trace the winning setting. A final setting tells you what the program used. A trace of successive overrides explains how that value won.

## Predict the output

[Source](../examples/114.py) · [Replay guide](../visualizations/README.md)

```python
base = {"mode": "brief", "limit": 3}
profile = {"mode": "detailed"}
flags = {"mode": "brief"}
active = {}
for source, data in [("defaults", base), ("profile", profile), ("CLI", flags)]:
    active = active | data
    print(source, active["mode"])
print(active["limit"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`base = {"mode": "brief", "limit": 3}`|Set two defaults.|
|2|`profile = {"mode": "detailed"}`|Override one field in the profile.|
|3|`flags = {"mode": "brief"}`|Supply a command-line preference.|
|4|`active = {}`|Begin with no merged settings.|
|5|`for source, data in [("defaults", base), ("profile", profile), ("CLI", flags)]:`|Visit sources by increasing priority.|
|6|`active = active \| data`|Apply an outer mapping union.|
|7|`print(source, active["mode"])`|Log the current choice.|
|8|`print(active["limit"])`|Check an untouched field.|

**Output**

```text
defaults brief
profile detailed
CLI brief
3
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

## Why it works

Logging the selected field after each merge reveals the last writer. A later mapping can override one field while earlier fields survive.

## What changes in this version?

What if the command line supplies no mode?　[Exercise](../exercises/114.py)

```python
base = {"mode": "brief", "limit": 3}
profile = {"mode": "detailed"}
flags = {}
active = {}
for source, data in [("defaults", base), ("profile", profile), ("CLI", flags)]:
    active = active | data
    print(source, active["mode"])
print(active["limit"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-flags = {"mode": "brief"}
+flags = {}
```

```text
defaults brief
profile detailed
CLI detailed
3
```

The profile's detailed choice remains. The limit still comes from the defaults.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 6 → 7 → 5 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`base = {"mode": "brief", "limit": 3}`|Set two defaults.|
|2|`profile = {"mode": "detailed"}`|Override one field in the profile.|
|3|`flags = {}`|The profile's detailed choice remains. The limit still comes from the defaults.|
|4|`active = {}`|Begin with no merged settings.|
|5|`for source, data in [("defaults", base), ("profile", profile), ("CLI", flags)]:`|Visit sources by increasing priority.|
|6|`active = active \| data`|Apply an outer mapping union.|
|7|`print(source, active["mode"])`|Log the current choice.|
|8|`print(active["limit"])`|Check an untouched field.|

- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `for`　Bind successive items from an iterable. [↗ 023](023%20Tracking%20a%20growing%20list%20of%20results.md)
- `in`　Test membership. Dictionaries test keys. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Independent review

Which path handles an absent option versus an explicit brief mode?

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/114%20%E9%85%8D%E7%BD%AE%E8%A6%86%E7%9B%96%E4%B8%8E%E5%88%86%E6%94%AF%E6%8E%92%E6%9F%A5.md) · [Contents](../SUMMARY.md) · [← 113](113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md) · [115 →](115%20Finding%20the%20error%20in%20a%20traceback.md)

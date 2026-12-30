[简体中文](../../book/021%20%E6%B5%85%E6%8B%B7%E8%B4%9D%E4%B8%8E%E6%B7%B1%E6%8B%B7%E8%B4%9D.md) · [Contents](../SUMMARY.md) · [← 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [022 →](022%20Which%20matching%20rule%20wins.md)

Part 3 · Containers and shared references · 21 / 158

# 021　Why did the backup change too?

Before you start · [017 When does a list change in place?](017%20When%20does%20a%20list%20change%20in%20place.md) · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md)

A backup dictionary looks independent until someone adds a tool to a nested list. Draw one box per dictionary and another per tool list. A new dictionary can still have an arrow pointing to a list owned by the original configuration.

## Predict the output

[Source](../examples/021.py) · [Replay guide](../visualizations/README.md)

```python
import copy
active = {"tools": ["find"]}
shallow = active.copy()
deep = copy.deepcopy(active)
active["tools"].append("summarize")
print(shallow["tools"], deep["tools"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import copy`|Load the copy utilities.|
|2|`active = {"tools": ["find"]}`|Nest a list inside a mapping.|
|3|`shallow = active.copy()`|Copy only the mapping.|
|4|`deep = copy.deepcopy(active)`|Copy the nested structure.|
|5|`active["tools"].append("summarize")`|Look up the original list and mutate it with append. shallow sees that same list, while deep has a separate one.|
|6|`print(shallow["tools"], deep["tools"])`|Inspect each backup.|

**Output**

```text
['find', 'summarize'] ['find']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `copy`　Make an outer copy that retains references to nested objects. [↗ 021](021%20Why%20did%20the%20backup%20change%20too.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `deepcopy`　Recursively copy a graph while tracking objects already copied. [↗ 021](021%20Why%20did%20the%20backup%20change%20too.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

A shallow copy creates a new outer mapping while retaining references to its values. A deep copy recursively copies this list too. Compare identities on both levels.

## What changes in this version?

Does replacing the entire list affect the backup?　[Exercise](../exercises/021.py)

```python
import copy
active = {"tools": ["find"]}
shallow = active.copy()
deep = copy.deepcopy(active)
active["tools"] = ["summarize"]
print(shallow["tools"], deep["tools"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -5 +5 @@
-active["tools"].append("summarize")
+active["tools"] = ["summarize"]
```

```text
['find'] ['find']
```

The new binding belongs to active alone. Both backups still hold the original one-item content.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`import copy`|Load the copy utilities.|
|2|`active = {"tools": ["find"]}`|Nest a list inside a mapping.|
|3|`shallow = active.copy()`|Copy only the mapping.|
|4|`deep = copy.deepcopy(active)`|Copy the nested structure.|
|5|`active["tools"] = ["summarize"]`|The new binding belongs to active alone. Both backups still hold the original one-item content.|
|6|`print(shallow["tools"], deep["tools"])`|Inspect each backup.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `copy`　Make an outer copy that retains references to nested objects. [↗ 021](021%20Why%20did%20the%20backup%20change%20too.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `deepcopy`　Recursively copy a graph while tracking objects already copied. [↗ 021](021%20Why%20did%20the%20backup%20change%20too.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Part review

Why does a shallow copy share the same history?

<details><summary>Suggested approach</summary>

The new outer container still refers to the inner list. Compare both identities.

</details>

## Independent review

Compare shallow is active with shallow["tools"] is active["tools"]. Replace append with an assignment to that key. Which backup changes?

[Workshop](../appendix/studio.md) · 004 Which nested object is shared?

---

[简体中文](../../book/021%20%E6%B5%85%E6%8B%B7%E8%B4%9D%E4%B8%8E%E6%B7%B1%E6%8B%B7%E8%B4%9D.md) · [Contents](../SUMMARY.md) · [← 020](020%20Finding%20duplicates%20and%20gaps%20with%20sets.md) · [022 →](022%20Which%20matching%20rule%20wins.md)

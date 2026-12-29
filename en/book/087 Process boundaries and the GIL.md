[简体中文](../../book/087%20%E8%BF%9B%E7%A8%8B%E9%9A%94%E7%A6%BB%E4%B8%8E%20GIL.md) · [Contents](../SUMMARY.md) · [← 086](086%20Collecting%20results%20from%20a%20thread%20pool.md) · [088 →](088%20When%20does%20a%20coroutine%20start%20running.md)

Part 13 · Concurrency, async and timing · 87 / 158

# 087　Process boundaries and the GIL

Before you start · [021 Why did the backup change too?](021%20Why%20did%20the%20backup%20change%20too.md) · [085 Who is waiting for whom?](085%20Who%20is%20waiting%20for%20whom.md)

A worker modifies a nested list. Model a process boundary by serializing and reconstructing the data locally. Separate processes normally have different address spaces. Serialization provides a way to transfer values. The interpreter lock and the sharing of nested data are different issues.

## Predict the output

[Source](../examples/087.py) · [Replay guide](../visualizations/README.md)

```python
import pickle
parent = {"tags": ["A"]}
payload = pickle.dumps(parent)
worker = pickle.loads(payload)
worker["tags"].append("B")
print(parent["tags"], worker["tags"])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import pickle`|Load the serializer.|
|2|`parent = {"tags": ["A"]}`|Prepare nested data.|
|3|`payload = pickle.dumps(parent)`|Serialize trusted local values.|
|4|`worker = pickle.loads(payload)`|Reconstruct the worker copy.|
|5|`worker["tags"].append("B")`|Edit the worker list.|
|6|`print(parent["tags"], worker["tags"])`|Compare both views.|

**Output**

```text
['A'] ['A', 'B']
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `parent`　The path one level above. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

## Why it works

A reconstructed object graph has independent storage here. This example starts no process and measures no GIL behavior. On conventional GIL builds threads in one interpreter share Python execution time. Never unpickle untrusted data.

## What changes in this version?

What if the worker uses a shallow copy?　[Exercise](../exercises/087.py)

```python
import pickle
parent = {"tags": ["A"]}
payload = pickle.dumps(parent)
worker = parent.copy()
worker["tags"].append("B")
print(parent["tags"], worker["tags"])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-worker = pickle.loads(payload)
+worker = parent.copy()
```

```text
['A', 'B'] ['A', 'B']
```

Both dictionaries now reference the same list. Appending B appears in the parent too.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`import pickle`|Load the serializer.|
|2|`parent = {"tags": ["A"]}`|Prepare nested data.|
|3|`payload = pickle.dumps(parent)`|Serialize trusted local values.|
|4|`worker = parent.copy()`|Both dictionaries now reference the same list. Appending B appears in the parent too.|
|5|`worker["tags"].append("B")`|Edit the worker list.|
|6|`print(parent["tags"], worker["tags"])`|Compare both views.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `parent`　The path one level above. [↗ 071](071%20Reading%20path%20components%20with%20pathlib.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `copy`　Make an outer copy that retains references to nested objects. [↗ 021](021%20Why%20did%20the%20backup%20change%20too.md)
- `append`　Add one item at the end in place and return None. [↗ 017](017%20When%20does%20a%20list%20change%20in%20place.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)

</details>

## Independent review

A shallow copy cannot model process isolation. Mutate a nested element.

[Workshop](../appendix/studio.md) · 069 What crosses the process boundary?

---

[简体中文](../../book/087%20%E8%BF%9B%E7%A8%8B%E9%9A%94%E7%A6%BB%E4%B8%8E%20GIL.md) · [Contents](../SUMMARY.md) · [← 086](086%20Collecting%20results%20from%20a%20thread%20pool.md) · [088 →](088%20When%20does%20a%20coroutine%20start%20running.md)

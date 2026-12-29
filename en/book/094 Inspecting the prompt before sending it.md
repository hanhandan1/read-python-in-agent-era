[简体中文](../../book/094%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E7%BB%84%E8%A3%85.md) · [Contents](../SUMMARY.md) · [← 093](093%20Dividing%20up%20the%20context%20window.md) · [095 →](095%20How%20attention%20combines%20clues.md)

Part 14 · What the model sees · 94 / 158

# 094　Inspecting the prompt before sending it

Before you start · [073 What do the quotes in JSON contain?](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [093 Dividing up the context window](093%20Dividing%20up%20the%20context%20window.md)

Read the exact packet before blaming the model. Which field specifies what to do? A prompt can combine a task, source material and an output contract. Give each a clear boundary so a reviewer can tell which part changed.

## Predict the output

[Source](../examples/094.py) · [Replay guide](../visualizations/README.md)

```python
import json
article = "Submit by Friday"
task = "extract the deadline"
request = {"task": task, "material": article, "format": "one sentence"}
print(json.dumps(request, ensure_ascii=False))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load serialization support.|
|2|`article = "Submit by Friday"`|Supply the source sentence.|
|3|`task = "extract the deadline"`|Name the operation.|
|4|`request = {"task": task, "material": article, "format": "one sentence"}`|Assemble a structured request.|
|5|`print(json.dumps(request, ensure_ascii=False))`|Display the request locally.|

**Output**

```text
{"task": "extract the deadline", "material": "Submit by Friday", "format": "one sentence"}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

Separating instructions, material and format lets you inspect changes independently. JSON serialization alone provides no guarantee that a model will follow the instruction.

## What changes in this version?

Will changing the task rewrite the source?　[Exercise](../exercises/094.py)

```python
import json
article = "Submit by Friday"
task = "turn this into a reminder"
request = {"task": task, "material": article, "format": "one sentence"}
print(json.dumps(request, ensure_ascii=False))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-task = "extract the deadline"
+task = "turn this into a reminder"
```

```text
{"task": "turn this into a reminder", "material": "Submit by Friday", "format": "one sentence"}
```

Only the task field changes. The Friday deadline and format stay fixed. No model is called.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load serialization support.|
|2|`article = "Submit by Friday"`|Supply the source sentence.|
|3|`task = "turn this into a reminder"`|Only the task field changes. The Friday deadline and format stay fixed. No model is called.|
|4|`request = {"task": task, "material": article, "format": "one sentence"}`|Assemble a structured request.|
|5|`print(json.dumps(request, ensure_ascii=False))`|Display the request locally.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Change the instruction but keep the input fixed. Inspect the final prompt.

[Workshop](../appendix/studio.md) · 090 Which instructions survive formatting?

---

[简体中文](../../book/094%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E7%BB%84%E8%A3%85.md) · [Contents](../SUMMARY.md) · [← 093](093%20Dividing%20up%20the%20context%20window.md) · [095 →](095%20How%20attention%20combines%20clues.md)

[简体中文](../../book/073%20JSON%20%E7%BC%96%E8%A7%A3%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 072](072%20Where%20does%20the%20next%20read%20begin.md) · [074 →](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)

Part 11 · Files, text and the standard library · 73 / 158

# 073　What do the quotes in JSON contain?

Before you start · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md) · [072 Where does the next read() begin?](072%20Where%20does%20the%20next%20read%20begin.md)

A JSON document can look like a dictionary while still being a string. Check the type at each boundary. JSON represents a small family of portable values. Python objects must be serialized before transport. A quote in the representation may itself need escaping.

## Predict the output

[Source](../examples/073.py) · [Replay guide](../visualizations/README.md)

```python
import json
record = {"title": "index", "done": False, "page": None}
wire = json.dumps(record, ensure_ascii=False)
print(wire)
value = json.loads(wire)
print(type(value).__name__, value)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load the JSON codec.|
|2|`record = {"title": "index", "done": False, "page": None}`|Build a Python record.|
|3|`wire = json.dumps(record, ensure_ascii=False)`|Serialize to Unicode text.|
|4|`print(wire)`|Inspect the wire representation.|
|5|`value = json.loads(wire)`|Decode one layer.|
|6|`print(type(value).__name__, value)`|Check the resulting type and value.|

**Output**

```text
{"title": "index", "done": false, "page": null}
dict {'title': 'index', 'done': False, 'page': None}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)

## Why it works

Serialization maps False and None to JSON literals. One decoding step reverses one encoding step. A double-encoded object has a string at the outer level.

## What changes in this version?

Why do quotes and slashes appear?　[Exercise](../exercises/073.py)

```python
import json
record = {"title": "index", "done": False, "page": None}
wire = json.dumps(json.dumps(record, ensure_ascii=False), ensure_ascii=False)
print(wire)
value = json.loads(wire)
print(type(value).__name__, value)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-wire = json.dumps(record, ensure_ascii=False)
+wire = json.dumps(json.dumps(record, ensure_ascii=False), ensure_ascii=False)
```

```text
"{\"title\": \"index\", \"done\": false, \"page\": null}"
str {"title": "index", "done": false, "page": null}
```

The outer encoder escapes the inner quotes. One loads call leaves JSON text instead of a dictionary.

`1 → 2 → 3 → 4 → 5 → 6`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load the JSON codec.|
|2|`record = {"title": "index", "done": False, "page": None}`|Build a Python record.|
|3|`wire = json.dumps(json.dumps(record, ensure_ascii=False), ensure_ascii=False)`|The outer encoder escapes the inner quotes. One loads call leaves JSON text instead of a dictionary.|
|4|`print(wire)`|Inspect the wire representation.|
|5|`value = json.loads(wire)`|Decode one layer.|
|6|`print(type(value).__name__, value)`|Check the resulting type and value.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `None`　The singleton commonly used for absence or a missing return value. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `type`　With one argument, return its runtime class. [↗ 004](004%20Why%20does%20typing%203%20give%20us%2033.md)
- `__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](006%20Where%20does%20a%20script%20start.md)

</details>

## Independent review

Inspect the type after one decode. Text can reveal double serialization.

[Workshop](../appendix/studio.md) · Open the stack and variable animation in this lesson.

---

[简体中文](../../book/073%20JSON%20%E7%BC%96%E8%A7%A3%E7%A0%81.md) · [Contents](../SUMMARY.md) · [← 072](072%20Where%20does%20the%20next%20read%20begin.md) · [074 →](074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)

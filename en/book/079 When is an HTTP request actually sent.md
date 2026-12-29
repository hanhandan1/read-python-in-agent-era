[简体中文](../../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · [Contents](../SUMMARY.md) · [← 078](078%20What%20happens%20to%20in%20a%20search%20query.md) · [080 →](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md)

Part 12 · Network requests and databases · 79 / 158

# 079　When is an HTTP request actually sent?

Before you start · [072 Where does the next read() begin?](072%20Where%20does%20the%20next%20read%20begin.md) · [078 What happens to & in a search query?](078%20What%20happens%20to%20in%20a%20search%20query.md)

A request object already shows a method and a body. Has any data left the machine? A request has a method, a destination, headers and sometimes a body. Text must become bytes before it travels over a byte-oriented transport.

## Predict the output

[Source](../examples/079.py) · [Replay guide](../visualizations/README.md)

```python
from urllib.request import Request
import json
payload = json.dumps({"title": "€"}, ensure_ascii=False)
body = payload.encode("utf-8")
req = Request("https://example.invalid/notes", data=body, method="POST")
req.add_header("Content-Type", "application/json")
print(req.get_method(), req.selector)
print(len(payload), len(req.data))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`from urllib.request import Request`|Import the request builder.|
|2|`import json`|Load JSON support.|
|3|`payload = json.dumps({"title": "€"}, ensure_ascii=False)`|Keep the euro sign literal.|
|4|`body = payload.encode("utf-8")`|Encode the text as UTF-8.|
|5|`req = Request("https://example.invalid/notes", data=body, method="POST")`|Build a POST without sending it.|
|6|`req.add_header("Content-Type", "application/json")`|Declare the body format.|
|7|`print(req.get_method(), req.selector)`|Read method and path.|
|8|`print(len(payload), len(req.data))`|Compare text and bytes.|

**Output**

```text
POST /notes
14 16
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Request`　Prepare an HTTP request without sending it. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `add_header`　Attach a header field. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `get_method`　Read the request method. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

## Why it works

Constructing a Request only prepares data. A transport such as urlopen would send it. Compare character and byte lengths before assuming a payload size.

## What changes in this version?

Why do both lengths become nineteen?　[Exercise](../exercises/079.py)

```python
from urllib.request import Request
import json
payload = json.dumps({"title": "€"}, ensure_ascii=True)
body = payload.encode("utf-8")
req = Request("https://example.invalid/notes", data=body, method="POST")
req.add_header("Content-Type", "application/json")
print(req.get_method(), req.selector)
print(len(payload), len(req.data))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -3 +3 @@
-payload = json.dumps({"title": "€"}, ensure_ascii=False)
+payload = json.dumps({"title": "€"}, ensure_ascii=True)
```

```text
POST /notes
19 19
```

The ASCII escape for the euro sign occupies six characters. All characters now encode as one byte each.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`from urllib.request import Request`|Import the request builder.|
|2|`import json`|Load JSON support.|
|3|`payload = json.dumps({"title": "€"}, ensure_ascii=True)`|The ASCII escape for the euro sign occupies six characters. All characters now encode as one byte each.|
|4|`body = payload.encode("utf-8")`|Encode the text as UTF-8.|
|5|`req = Request("https://example.invalid/notes", data=body, method="POST")`|Build a POST without sending it.|
|6|`req.add_header("Content-Type", "application/json")`|Declare the body format.|
|7|`print(req.get_method(), req.selector)`|Read method and path.|
|8|`print(len(payload), len(req.data))`|Compare text and bytes.|

- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `Request`　Prepare an HTTP request without sending it. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `True`　The positive Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `encode`　Convert text into bytes with a codec. [↗ 072](072%20Where%20does%20the%20next%20read%20begin.md)
- `add_header`　Attach a header field. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `get_method`　Read the request method. [↗ 079](079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)
- `len`　Count elements. For text this counts code points. [↗ 010](010%20How%20many%20lines%20are%20in%20the%20log.md)

</details>

## Independent review

Inspect payload bytes. Escaping can change the transmitted length.

[Workshop](../appendix/studio.md) · 008 How does a request travel?

---

[简体中文](../../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · [Contents](../SUMMARY.md) · [← 078](078%20What%20happens%20to%20in%20a%20search%20query.md) · [080 →](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md)

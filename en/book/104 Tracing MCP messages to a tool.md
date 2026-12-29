[简体中文](../../book/104%20MCP%20%E6%B6%88%E6%81%AF%E4%B8%8E%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 103](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md) · [105 →](105%20Memory%20planning%20and%20stopping%20conditions.md)

Part 15 · Tool calls and the agent loop · 104 / 158

# 104　Tracing MCP messages to a tool

Before you start · [073 What do the quotes in JSON contain?](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · [103 Why a tool result needs a call ID](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md)

Read a single MCP tool request from outside inward. Find the protocol method, tool name and actual input. MCP gives clients and servers a common way to describe and invoke tools. This isolated packet is one step inside a larger connection lifecycle.

## Predict the output

[Source](../examples/104.py) · [Replay guide](../visualizations/README.md)

```python
import json
params = {"name": "lookup", "arguments": {"page": 8}}
message = {"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": params}
print(json.dumps(message, ensure_ascii=False))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load JSON support.|
|2|`params = {"name": "lookup", "arguments": {"page": 8}}`|Nest the page argument under the tool name.|
|3|`message = {"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": params}`|Add the request envelope.|
|4|`print(json.dumps(message, ensure_ascii=False))`|Inspect the serialized packet.|

**Output**

```text
{"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": {"name": "lookup", "arguments": {"page": 8}}}
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

The JSON-RPC ID pairs a reply with this request. The method selects tools/call and params selects the tool. Serialization here performs no handshake or transport.

## What changes in this version?

Does selecting page fifteen change the routing?　[Exercise](../exercises/104.py)

```python
import json
params = {"name": "lookup", "arguments": {"page": 15}}
message = {"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": params}
print(json.dumps(message, ensure_ascii=False))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-params = {"name": "lookup", "arguments": {"page": 8}}
+params = {"name": "lookup", "arguments": {"page": 15}}
```

```text
{"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": {"name": "lookup", "arguments": {"page": 15}}}
```

Only the nested argument changes. The tool name, method and illustrative request ID stay the same across separate runs.

`1 → 2 → 3 → 4`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Load JSON support.|
|2|`params = {"name": "lookup", "arguments": {"page": 15}}`|Only the nested argument changes. The tool name, method and illustrative request ID stay the same across separate runs.|
|3|`message = {"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": params}`|Add the request envelope.|
|4|`print(json.dumps(message, ensure_ascii=False))`|Inspect the serialized packet.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `False`　The negative Boolean value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

Check page bounds inside the tool. Protocol matching cannot validate business rules.

[Workshop](../appendix/studio.md) · 101 Where does the client send the name?

---

[简体中文](../../book/104%20MCP%20%E6%B6%88%E6%81%AF%E4%B8%8E%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.md) · [Contents](../SUMMARY.md) · [← 103](103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md) · [105 →](105%20Memory%20planning%20and%20stopping%20conditions.md)

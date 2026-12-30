[简体中文](../../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md) · [Contents](../SUMMARY.md) · [← 143](143%20Memory%20isolation%20and%20expiry.md) · [145 →](145%20Skill%20manifests%20and%20capabilities.md)

Part 23 · Connecting memory and collaborators · 144 / 158

# 144　MCP client and server roles

Before you start · [104 Tracing MCP messages to a tool](104%20Tracing%20MCP%20messages%20to%20a%20tool.md) · [141 Writing an agent observation loop](141%20Writing%20an%20agent%20observation%20loop.md)

A client requests a tool and a server dispatches it. Collapse transport into a function call and trace the reply to its request.

## Predict the output

[Source](../examples/144.py) · [Replay guide](../visualizations/README.md)

```python
delta = 0
def server(req):
    name = req["params"]["name"]
    text = {"entry": "main.py"}[name]
    block = {"type": "text", "text": text}
    return {"jsonrpc": "2.0", "id": req["id"] + delta, "result": {"content": [block]}}
call = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "entry", "arguments": {}}}
reply = server(call)
print(reply["result"]["content"][0]["text"] if reply["id"] == call["id"] else "mismatch")
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`delta = 0`|Model a response ID offset.|
|2|`def server(req):`|Receive a local request.|
|3|`name = req["params"]["name"]`|Read the proposed tool.|
|4|`text = {"entry": "main.py"}[name]`|Resolve this known read-only request.|
|5|`block = {"type": "text", "text": text}`|Build a text block.|
|6|`return {"jsonrpc": "2.0", "id": req["id"] + delta, "result": {"content": [block]}}`|Attach a correlation ID.|
|7|`call = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "entry", "arguments": {}}}`|Build the client request.|
|8|`reply = server(call)`|Simulate a round trip.|
|9|`print(reply["result"]["content"][0]["text"] if reply["id"] == call["id"] else "mismatch")`|Compare the reply ID with the request ID before reading the text. A mismatch prints mismatch after the server has already done the lookup.|

**Output**

```text
main.py
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 7 → 8 → 3 → 4 → 5 → 6 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `jsonrpc`　Identify the JSON-RPC version. Separate fields specify tool name and request identity. [↗ 144](144%20MCP%20client%20and%20server%20roles.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

## Why it works

A full connection initializes, negotiates capabilities and lists tools before tools/call. This success-path slice omits transport and error envelopes. Follow the response ID. Reading content without correlation can mix concurrent calls.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

[Lab 15 · Matching MCP results](../visualizations/README.md#lab15)

## What changes in this version?

If the reply ID changes, did the tool run?　[Exercise](../exercises/144.py)

```python
delta = 1
def server(req):
    name = req["params"]["name"]
    text = {"entry": "main.py"}[name]
    block = {"type": "text", "text": text}
    return {"jsonrpc": "2.0", "id": req["id"] + delta, "result": {"content": [block]}}
call = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "entry", "arguments": {}}}
reply = server(call)
print(reply["result"]["content"][0]["text"] if reply["id"] == call["id"] else "mismatch")
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -1 +1 @@
-delta = 0
+delta = 1
```

```text
mismatch
```

The server already computed the text. Rejecting a mismatched reply cannot undo a server action.

`1 → 2 → 7 → 8 → 3 → 4 → 5 → 6 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`delta = 1`|The server already computed the text. Rejecting a mismatched reply cannot undo a server action.|
|2|`def server(req):`|Receive a local request.|
|3|`name = req["params"]["name"]`|Read the proposed tool.|
|4|`text = {"entry": "main.py"}[name]`|Resolve this known read-only request.|
|5|`block = {"type": "text", "text": text}`|Build a text block.|
|6|`return {"jsonrpc": "2.0", "id": req["id"] + delta, "result": {"content": [block]}}`|Attach a correlation ID.|
|7|`call = {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "entry", "arguments": {}}}`|Build the client request.|
|8|`reply = server(call)`|Simulate a round trip.|
|9|`print(reply["result"]["content"][0]["text"] if reply["id"] == call["id"] else "mismatch")`|Request 7 received reply 8. The lookup has already run. The client prints mismatch and discards the result.|

- `jsonrpc`　Identify the JSON-RPC version. Separate fields specify tool name and request identity. [↗ 144](144%20MCP%20client%20and%20server%20roles.md)
- `{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `==`　Compare values for equality. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)
- `return`　End a function call with a result, defaulting to None. [↗ 029](029%20When%20does%20a%20function%20run.md)

</details>

## Independent review

For request 7 and offset 1, predict the reply ID and printed output. How far has the server run when the client prints mismatch?

[Workshop](../appendix/studio.md) · 015 Which request owns each reply?

---

[简体中文](../../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md) · [Contents](../SUMMARY.md) · [← 143](143%20Memory%20isolation%20and%20expiry.md) · [145 →](145%20Skill%20manifests%20and%20capabilities.md)

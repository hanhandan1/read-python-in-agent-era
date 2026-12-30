[简体中文](../../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md) · [Contents](../SUMMARY.md) · [← 135](135%20Adapters%20and%20dependency%20injection.md) · [137 →](137%20Unique%20constraints%20and%20duplicate%20writes.md)

Part 21 · Moving data across interfaces · 136 / 158

# 136　Streaming APIs and message boundaries

> Identify when a message or a write is complete.

```mermaid
flowchart LR
    N0["Receive"] --> N1["Frame"] --> N2["Parse"] --> N3["Commit"]
```

Before you start · [080 Is HTTP 200 enough to trust an answer?](080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md) · [135 Adapters and dependency injection](135%20Adapters%20and%20dependency%20injection.md)

A delivery ends halfway through a JSON object. What can the UI safely display?

## Predict the output

[Source](../examples/136.py) · [Replay guide](../visualizations/README.md)

```python
import json
chunks = [b'{"n":', b'1}\n{"n":2}\n']
buf = b""
for piece in chunks:
    buf += piece
    while b"\n" in buf:
        line, _, buf = buf.partition(b"\n")
        print(json.loads(line)["n"])
print(bool(buf))
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Import json. The call to loads waits until a complete line is available.|
|2|`chunks = [b'{"n":', b'1}\n{"n":2}\n']`|Split one record and coalesce the rest.|
|3|`buf = b""`|Keep incomplete bytes.|
|4|`for piece in chunks:`|Read in arrival order.|
|5|`buf += piece`|Append incoming bytes.|
|6|`while b"\n" in buf:`|Keep splitting while a newline remains. One chunk can finish a previous message and contain another.|
|7|`line, _, buf = buf.partition(b"\n")`|Split at the first newline. line gets the preceding bytes, _ gets the delimiter, and buf keeps the remaining bytes.|
|8|`print(json.loads(line)["n"])`|Deliver the number after parsing.|
|9|`print(bool(buf))`|Flag unfinished data.|

**Output**

```text
1
2
False
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 6 → 7 → 8 → 6 → 7 → 8 → 6 → 4 → 9`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `bytes.partition`　Split at the first separator and return the prefix, separator and remainder. [↗ 136](136%20Streaming%20APIs%20and%20message%20boundaries.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## Why it works

This protocol uses one JSON document per line. bytes.partition locates a delimiter and leaves the rest for later. Decoding each chunk risks splitting even a UTF-8 character. HTTPX iter_lines handles line boundaries. SSE also requires event fields and blank-line handling.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

[Lab 14 · Framing a streamed reply](../visualizations/README.md#lab14)

## What changes in this version?

Will the second event be committed without its newline?　[Exercise](../exercises/136.py)

```python
import json
chunks = [b'{"n":', b'1}\n{"n":2}']
buf = b""
for piece in chunks:
    buf += piece
    while b"\n" in buf:
        line, _, buf = buf.partition(b"\n")
        print(json.loads(line)["n"])
print(bool(buf))
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-chunks = [b'{"n":', b'1}\n{"n":2}\n']
+chunks = [b'{"n":', b'1}\n{"n":2}']
```

```text
1
True
```

The framing rule requires a newline. The tail stays buffered. At connection close report truncation instead of discarding it.

`1 → 2 → 3 → 4 → 5 → 6 → 4 → 5 → 6 → 7 → 8 → 6 → 4 → 9`

|Line|Source|What happens|
|---:|---|---|
|1|`import json`|Import json. The call to loads waits until a complete line is available.|
|2|`chunks = [b'{"n":', b'1}\n{"n":2}']`|The framing rule requires a newline. The tail stays buffered. At connection close report truncation instead of discarding it.|
|3|`buf = b""`|Keep incomplete bytes.|
|4|`for piece in chunks:`|Read in arrival order.|
|5|`buf += piece`|Append incoming bytes.|
|6|`while b"\n" in buf:`|The first newline ends the first record. No delimiter remains, so the loop stops with the second record in buf.|
|7|`line, _, buf = buf.partition(b"\n")`|Split at the first newline. line gets the preceding bytes, _ gets the delimiter, and buf keeps the remaining bytes.|
|8|`print(json.loads(line)["n"])`|Deliver the number after parsing.|
|9|`print(bool(buf))`|Flag unfinished data.|

- `bytes.partition`　Split at the first separator and return the prefix, separator and remainder. [↗ 136](136%20Streaming%20APIs%20and%20message%20boundaries.md)
- `while`　Repeat while a condition remains true. [↗ 025](025%20Finding%20the%20exit%20from%20a%20while%20loop.md)
- `loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)
- `bool`　Convert a value to its truth value. [↗ 012](012%20Will%20a%20request%20at%20the%20limit%20pass.md)

</details>

## Independent review

After the second chunk arrives, write down the bytes left in buf after each partition. Remove only the last newline. Why must the second record wait even if its JSON is valid?

[Workshop](../appendix/studio.md) · 014 Which bytes remain in the buffer?

---

[简体中文](../../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md) · [Contents](../SUMMARY.md) · [← 135](135%20Adapters%20and%20dependency%20injection.md) · [137 →](137%20Unique%20constraints%20and%20duplicate%20writes.md)

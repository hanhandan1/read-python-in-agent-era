[简体中文](../../../projects/api/README.md) · [Contents](../../SUMMARY.md)

# An API round trip in memory

Compare GET /books/a with GET /books/8. The first returns 400 before conversion. The second passes validation and returns 404 only after the catalog lookup.

Separate path shape, method, numeric format and missing records. No socket or authentication layer is involved.

[Program](main.py)

```powershell
python en/projects/api/main.py
```

```python
import json
catalog = {7: "Hill", 9: "Sea"}
def handle(method, path):
    parts = path.split("/")
    if len(parts) != 3 or parts[:2] != ["", "books"]:
        return 404, {"error": "unknown path"}
    if method != "GET":
        return 405, {"error": "unsupported method"}
    raw = parts[2]
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):
        return 400, {"error": "invalid ID"}
    key = int(raw)
    if key not in catalog:
        return 404, {"error": "book not found"}
    return 200, {"title": catalog[key]}
for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:
    status, body = handle(method, path)
    print(status, json.dumps(body, ensure_ascii=False))
```

## Line by line

|Line|Code|Reason|
|---:|---|---|
|1|`import json`|Use JSON for the final response.|
|2|`catalog = {7: "Hill", 9: "Sea"}`|Use integer IDs.|
|3|`def handle(method, path):`|Accept a method and path.|
|4|`parts = path.split("/")`|Separate segments.|
|5|`if len(parts) != 3 or parts[:2] != ["", "books"]:`|Require a books route with one ID.|
|6|`return 404, {"error": "unknown path"}`|Reject a malformed path.|
|7|`if method != "GET":`|Check the verb.|
|8|`return 405, {"error": "unsupported method"}`|Reject unsupported methods.|
|9|`raw = parts[2]`|Extract the raw identifier.|
|10|`if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):`|Demand short ASCII digits.|
|11|`return 400, {"error": "invalid ID"}`|Report invalid input.|
|12|`key = int(raw)`|Convert after validation.|
|13|`if key not in catalog:`|Check membership.|
|14|`return 404, {"error": "book not found"}`|Report a missing book.|
|15|`return 200, {"title": catalog[key]}`|Return the matching title.|
|16|`for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:`|Exercise four distinct branches.|
|17|`status, body = handle(method, path)`|Unpack status and body.|
|18|`print(status, json.dumps(body, ensure_ascii=False))`|Serialize only the body.|

## Output

```text
200 {"title": "Hill"}
400 {"error": "invalid ID"}
405 {"error": "unsupported method"}
404 {"error": "book not found"}
```

## Review

[004 Why does typing 3 give us 33?](../../book/004%20Why%20does%20typing%203%20give%20us%2033.md) · A pair of strings concatenates. Integers add numerically. Convert at the input boundary and handle invalid digits there.

[013 How a default turns zero retries into three](../../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md) · or returns the first truthy operand or the last operand. and stops at the first falsy operand. Only not necessarily produces a Boolean here.

[073 What do the quotes in JSON contain?](../../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · Serialization maps False and None to JSON literals. One decoding step reverses one encoding step. A double-encoded object has a string at the outer level.

[082 Mapping a route to a handler](../../book/082%20Mapping%20a%20route%20to%20a%20handler.md) · A pair of method and path chooses the handler. If no pair matches, checking path existence distinguishes 405 from 404 in this small dispatcher.

## Would a request for 007 find Hill?

<details><summary>Check the reasoning</summary>

Integer conversion gives seven. A fixed-width identifier would call for a string key and an explicit leading-zero policy.

</details>

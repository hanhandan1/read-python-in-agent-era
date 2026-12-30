[简体中文](../../../projects/logs/README.md) · [Contents](../../SUMMARY.md)

# Counting failures

Mark the two A records. They count as two failures but share one task ID. Find the two invalid records and distinguish the JSON error from the missing fields.

Three failures can belong to two tasks. Keep invalid records in a separate count.

[Program](main.py)

```powershell
python en/projects/logs/main.py
```

```python
import json
from collections import Counter
raw = ['{"id":"A","ok":false}', '{"id":"A","ok":false}', 'broken', '{"id":"B","ok":false}', '{}']
failures = Counter()
invalid = 0
for line in raw:
    try:
        data = json.loads(line)
    except json.JSONDecodeError:
        invalid += 1
        continue
    if not isinstance(data, dict) or not isinstance(data.get("id"), str) or not data["id"].strip() or type(data.get("ok")) is not bool:
        invalid += 1
        continue
    if not data["ok"]:
        failures[data["id"]] += 1
print("failed events", failures.total(), "distinct tasks", len(failures), "invalid records", invalid)
```

## Line by line

|Line|Code|Reason|
|---:|---|---|
|1|`import json`|Load JSON decoding.|
|2|`from collections import Counter`|Import a frequency counter.|
|3|`raw = ['{"id":"A","ok":false}', '{"id":"A","ok":false}', 'broken', '{"id":"B","ok":false}', '{}']`|Include two events for A and two malformed records.|
|4|`failures = Counter()`|Count by ID.|
|5|`invalid = 0`|Start a separate invalid counter.|
|6|`for line in raw:`|Read each record.|
|7|`try:`|Protect decoding.|
|8|`data = json.loads(line)`|Parse one line.|
|9|`except json.JSONDecodeError:`|Recognize a syntax error.|
|10|`invalid += 1`|Count the bad line.|
|11|`continue`|Skip further checks for it.|
|12|`if not isinstance(data, dict) or not isinstance(data.get("id"), str) or not data["id"].strip() or type(data.get("ok")) is not bool:`|Validate top-level shape, ID and exact Boolean type.|
|13|`invalid += 1`|Count a malformed object.|
|14|`continue`|Skip it.|
|15|`if not data["ok"]:`|Keep only failed events.|
|16|`failures[data["id"]] += 1`|Increment this ID.|
|17|`print("failed events", failures.total(), "distinct tasks", len(failures), "invalid records", invalid)`|Compare event total, distinct tasks and bad inputs.|

## Output

```text
failed events 3 distinct tasks 2 invalid records 2
```

## Review

[027 How exceptions change control flow](../../book/027%20How%20exceptions%20change%20control%20flow.md) · Catch the conversion error close to int. The else suite runs after a successful try. Range validation is a separate step.

[063 Validating an unknown page count](../../book/063%20Validating%20an%20unknown%20page%20count.md) · bool is a subclass of int. The exact type test deliberately excludes it before checking the inclusive range. Different policies may accept subclasses.

[073 What do the quotes in JSON contain?](../../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md) · Serialization maps False and None to JSON literals. One decoding step reverses one encoding step. A double-encoded object has a string at the outer level.

[077 The most frequent tool and the first tool](../../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md) · Counter tracks frequencies and preserves first encounter order for ties. Subscript access to a missing count yields zero without recording an event.

## If another failure for A arrives, which count changes?

<details><summary>Check the reasoning</summary>

Only the event total increases. A was already a key. A valid success would change neither failure count.

</details>

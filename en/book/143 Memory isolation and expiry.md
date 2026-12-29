[简体中文](../../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md) · [Contents](../SUMMARY.md) · [← 142](142%20Choosing%20prompt%20context.md) · [144 →](144%20MCP%20client%20and%20server%20roles.md)

Part 23 · Connecting memory and collaborators · 143 / 158

# 143　Memory isolation and expiry

> Keep a verifiable source, ID or version at each handoff.

```mermaid
flowchart LR
    N0["Store"] --> N1["Protocol"] --> N2["Authorize"] --> N3["Retrieve"] --> N4["Hand off"] --> N5["Schedule"]
```

Before you start · [137 Unique constraints and duplicate writes](137%20Unique%20constraints%20and%20duplicate%20writes.md) · [142 Choosing prompt context](142%20Choosing%20prompt%20context.md)

Is last week's test command still valid? Model a persistent table's read policy with a dictionary.

## Predict the output

[Source](../examples/143.py) · [Replay guide](../visualizations/README.md)

```python
memory = {("ana", "book"): ("pytest", 10, "user")}
now = 9
row = memory.get(("ana", "book"))
valid = row is not None and now < row[1]
print(row[0] if valid else None)
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`memory = {("ana", "book"): ("pytest", 10, "user")}`|Store command, deadline and source.|
|2|`now = 9`|Use a fixed clock for reproducibility.|
|3|`row = memory.get(("ana", "book"))`|Look up both scope components.|
|4|`valid = row is not None and now < row[1]`|Check presence before accessing expiry.|
|5|`print(row[0] if valid else None)`|Expose only a live preference.|

**Output**

```text
pytest
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `Composite key`　Pair the user and repository in one immutable tuple to identify a memory record. [↗ 143](143%20Memory%20isolation%20and%20expiry.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

## Why it works

Key records by user and repository and store source and expiry. Follow get into the time check. The same pair can be a composite database key. A remembered preference never grants execution permission.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Is a memory valid at the exact expiry time?　[Exercise](../exercises/143.py)

```python
memory = {("ana", "book"): ("pytest", 10, "user")}
now = 10
row = memory.get(("ana", "book"))
valid = row is not None and now < row[1]
print(row[0] if valid else None)
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -2 +2 @@
-now = 9
+now = 10
```

```text
None
```

The upper bound is exclusive. Expired data stays in storage but is no longer returned. Physical cleanup is separate.

`1 → 2 → 3 → 4 → 5`

|Line|Source|What happens|
|---:|---|---|
|1|`memory = {("ana", "book"): ("pytest", 10, "user")}`|Store command, deadline and source.|
|2|`now = 10`|The upper bound is exclusive. Expired data stays in storage but is no longer returned. Physical cleanup is separate.|
|3|`row = memory.get(("ana", "book"))`|Look up both scope components.|
|4|`valid = row is not None and now < row[1]`|Check presence before accessing expiry.|
|5|`print(row[0] if valid else None)`|Expose only a live preference.|

- `Composite key`　Pair the user and repository in one immutable tuple to identify a memory record. [↗ 143](143%20Memory%20isolation%20and%20expiry.md)
- `get`　Read a key with a fallback for absence only. [↗ 019](019%20Missing%20fields%20in%20dictionaries.md)
- `is`　Compare identity. Use this for the None sentinel. [↗ 014](014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)
- `and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

</details>

## Independent review

Query just before, at and after expiry, then switch users.

[Workshop](../appendix/studio.md) · 085 Who can see an expired record?

---

[简体中文](../../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md) · [Contents](../SUMMARY.md) · [← 142](142%20Choosing%20prompt%20context.md) · [144 →](144%20MCP%20client%20and%20server%20roles.md)

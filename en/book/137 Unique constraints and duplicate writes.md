[简体中文](../../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md) · [Contents](../SUMMARY.md) · [← 136](136%20Streaming%20APIs%20and%20message%20boundaries.md) · [138 →](138%20Vector%20shapes%20and%20embedding%20lookup.md)

Part 21 · Moving data across interfaces · 137 / 158

# 137　Unique constraints and duplicate writes

Before you start · [083 Who fills in SQL placeholders?](083%20Who%20fills%20in%20SQL%20placeholders.md) · [084 Using two reads to see transaction boundaries](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

A tool loses its receipt after writing. How can storage recognize the same job on a retry?

## Predict the output

[Source](../examples/137.py) · [Replay guide](../visualizations/README.md)

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, result TEXT)")
key = "a"
with db:
    db.executemany("INSERT INTO jobs VALUES (?, ?) ON CONFLICT(id) DO NOTHING", [("a", "ok"), (key, "ok")])
print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])
db.close()
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Use embedded SQLite.|
|2|`db = sqlite3.connect(":memory:")`|Open transient storage.|
|3|`db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, result TEXT)")`|Make job IDs unique.|
|4|`key = "a"`|Select the retry key.|
|5|`with db:`|Commit on success and roll back on error.|
|6|`db.executemany("INSERT INTO jobs VALUES (?, ?) ON CONFLICT(id) DO NOTHING", [("a", "ok"), (key, "ok")])`|Bind two writes with a targeted conflict clause.|
|7|`print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])`|Read the count from the first column.|
|8|`db.close()`|Close the connection separately.|

**Output**

```text
1
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 5 → 7 → 8`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `ON CONFLICT`　Select a policy for a matching uniqueness conflict. This statement skips the conflicting insert. [↗ 137](137%20Unique%20constraints%20and%20duplicate%20writes.md)
- `executemany`　Execute one parameterized operation for multiple rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `fetchone`　Read one row or None when exhausted. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)

## Why it works

Enforce a unique business ID in storage. Follow execute into the conflict clause. Separate checks can both observe an empty slot under concurrency. Ignoring duplicates can also hide a changed payload, so compare the stored request in production.

[Follow the coding assistant](../projects/assistant/README.md) · [Library guide](../appendix/toolkit.md)

## What changes in this version?

Does a new ID overwrite the first row?　[Exercise](../exercises/137.py)

```python
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, result TEXT)")
key = "b"
with db:
    db.executemany("INSERT INTO jobs VALUES (?, ?) ON CONFLICT(id) DO NOTHING", [("a", "ok"), (key, "ok")])
print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])
db.close()
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -4 +4 @@
-key = "a"
+key = "b"
```

```text
2
```

The new key inserts a second row. Reusing the original key leaves the first result intact.

`1 → 2 → 3 → 4 → 5 → 6 → 5 → 7 → 8`

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Use embedded SQLite.|
|2|`db = sqlite3.connect(":memory:")`|Open transient storage.|
|3|`db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, result TEXT)")`|Make job IDs unique.|
|4|`key = "b"`|The new key inserts a second row. Reusing the original key leaves the first result intact.|
|5|`with db:`|Commit on success and roll back on error.|
|6|`db.executemany("INSERT INTO jobs VALUES (?, ?) ON CONFLICT(id) DO NOTHING", [("a", "ok"), (key, "ok")])`|Bind two writes with a targeted conflict clause.|
|7|`print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])`|Read the count from the first column.|
|8|`db.close()`|Close the connection separately.|

- `ON CONFLICT`　Select a policy for a matching uniqueness conflict. This statement skips the conflicting insert. [↗ 137](137%20Unique%20constraints%20and%20duplicate%20writes.md)
- `executemany`　Execute one parameterized operation for multiple rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `fetchone`　Read one row or None when exhausted. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)

</details>

## Part review

Should a reconnect repeat every write?

<details><summary>Suggested approach</summary>

Check receipts by stable ID and verify payload and commit state.

</details>

## Independent review

Reuse a key with different data and identify which record survives.

[Workshop](../appendix/studio.md) · 084 What if a key is inserted twice?

---

[简体中文](../../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md) · [Contents](../SUMMARY.md) · [← 136](136%20Streaming%20APIs%20and%20message%20boundaries.md) · [138 →](138%20Vector%20shapes%20and%20embedding%20lookup.md)

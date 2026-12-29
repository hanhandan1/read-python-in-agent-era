[简体中文](../../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · [Contents](../SUMMARY.md) · [← 083](083%20Who%20fills%20in%20SQL%20placeholders.md) · [085 →](085%20Who%20is%20waiting%20for%20whom.md)

Part 12 · Network requests and databases · 84 / 158

# 084　Using two reads to see transaction boundaries

Before you start · [028 Who releases resources when a read fails?](028%20Who%20releases%20resources%20when%20a%20read%20fails.md) · [083 Who fills in SQL placeholders?](083%20Who%20fills%20in%20SQL%20placeholders.md)

A connection can read its own unfinished update. Does the first read prove persistence? A transaction groups changes that are committed or undone together. A read on the writing connection can observe a pending state another connection has not seen.

## Predict the output

[Source](../examples/084.py) · [Replay guide](../visualizations/README.md)

```python
import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, state TEXT)")
    db.execute("INSERT INTO jobs VALUES (1, 'draft')")
    db.commit()
    query = "SELECT state FROM jobs WHERE id = 1"
    db.execute("UPDATE jobs SET state = 'done' WHERE id = 1")
    print(db.execute(query).fetchone()[0])
    db.rollback()
    print(db.execute(query).fetchone()[0])
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Load SQLite.|
|2|`from contextlib import closing`|Use a closing context manager.|
|3|`with closing(sqlite3.connect(":memory:")) as db:`|Connect in memory.|
|4|`db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, state TEXT)")`|Define the job table.|
|5|`db.execute("INSERT INTO jobs VALUES (1, 'draft')")`|Insert a draft.|
|6|`db.commit()`|Establish the baseline.|
|7|`query = "SELECT state FROM jobs WHERE id = 1"`|Prepare a reusable query.|
|8|`db.execute("UPDATE jobs SET state = 'done' WHERE id = 1")`|Update within a new transaction.|
|9|`print(db.execute(query).fetchone()[0])`|Read the pending state.|
|10|`db.rollback()`|Undo the update.|
|11|`print(db.execute(query).fetchone()[0])`|Read the restored state.|

**Output**

```text
done
draft
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 3`

Repeated numbers can reflect loops or calls. Library internals are omitted.

</details>

### Quick review

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `connect`　Open a database connection. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `execute`　Run one SQL statement with optional parameters. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `commit`　Finalize the current transaction. [↗ 084](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `fetchone`　Read one row or None when exhausted. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `rollback`　Undo pending transactional changes. [↗ 084](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

## Why it works

Commit the baseline first. A rollback then undoes the later transaction only. Closing an in-memory database discards the entire database regardless of commit.

## What changes in this version?

What happens if the update is committed?　[Exercise](../exercises/084.py)

```python
import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, state TEXT)")
    db.execute("INSERT INTO jobs VALUES (1, 'draft')")
    db.commit()
    query = "SELECT state FROM jobs WHERE id = 1"
    db.execute("UPDATE jobs SET state = 'done' WHERE id = 1")
    print(db.execute(query).fetchone()[0])
    db.commit()
    print(db.execute(query).fetchone()[0])
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -10 +10 @@
-    db.rollback()
+    db.commit()
```

```text
done
done
```

Both reads show done. The second read now sees the committed change.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Load SQLite.|
|2|`from contextlib import closing`|Use a closing context manager.|
|3|`with closing(sqlite3.connect(":memory:")) as db:`|Connect in memory.|
|4|`db.execute("CREATE TABLE jobs (id INTEGER PRIMARY KEY, state TEXT)")`|Define the job table.|
|5|`db.execute("INSERT INTO jobs VALUES (1, 'draft')")`|Insert a draft.|
|6|`db.commit()`|Establish the baseline.|
|7|`query = "SELECT state FROM jobs WHERE id = 1"`|Prepare a reusable query.|
|8|`db.execute("UPDATE jobs SET state = 'done' WHERE id = 1")`|Update within a new transaction.|
|9|`print(db.execute(query).fetchone()[0])`|Read the pending state.|
|10|`db.commit()`|Both reads show done. The second read now sees the committed change.|
|11|`print(db.execute(query).fetchone()[0])`|Read the restored state.|

- `import`　Load a module and bind a name. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `from`　Select a name from a module in an import statement. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](055%20What%20happens%20when%20a%20with%20block%20ends.md)
- `()`　Call a callable, group expressions or enclose a tuple. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `.`　Look up an attribute on the object to the left. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `connect`　Open a database connection. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `as`　Introduce a local alias or bind a context result or exception. [↗ 005](005%20Tracing%20a%20tool%20back%20to%20its%20import.md)
- `:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `indentation`　Leading whitespace groups statements into suites. [↗ 006](006%20Where%20does%20a%20script%20start.md)
- `execute`　Run one SQL statement with optional parameters. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `commit`　Finalize the current transaction. [↗ 084](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `fetchone`　Read one row or None when exhausted. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)

</details>

## Part review

Does HTTP 200 prove an order was stored?

<details><summary>Suggested approach</summary>

Check the business response and transaction commit. Query the stored result independently.

</details>

## Independent review

Query after rollback to verify the visible state.

[Workshop](../appendix/studio.md) · 083 What survives commit or rollback?

---

[简体中文](../../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · [Contents](../SUMMARY.md) · [← 083](083%20Who%20fills%20in%20SQL%20placeholders.md) · [085 →](085%20Who%20is%20waiting%20for%20whom.md)

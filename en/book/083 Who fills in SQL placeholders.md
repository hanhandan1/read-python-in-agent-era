[简体中文](../../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · [Contents](../SUMMARY.md) · [← 082](082%20Mapping%20a%20route%20to%20a%20handler.md) · [084 →](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

Part 12 · Network requests and databases · 83 / 158

# 083　Who fills in SQL placeholders?

Before you start · [018 Why does a one-item tuple need a comma?](018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md) · [019 Missing fields in dictionaries](019%20Missing%20fields%20in%20dictionaries.md)

A title contains an apostrophe. Where does the data enter the SQL statement? The SQL string describes the operation. A separate argument carries data for placeholders, letting the driver handle values such as titles containing quotes.

## Predict the output

[Source](../examples/083.py) · [Replay guide](../visualizations/README.md)

```python
import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT)")
    rows = [(1, "Tom's book"), (2, "preface")]
    db.executemany("INSERT INTO notes VALUES (?, ?)", rows)
    title = "Tom's book"
    cursor = db.execute("SELECT id FROM notes WHERE title = ?", (title,))
    print(cursor.fetchall())
```

## Line by line

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Load SQLite.|
|2|`from contextlib import closing`|Arrange explicit connection cleanup.|
|3|`with closing(sqlite3.connect(":memory:")) as db:`|Open a private in-memory database.|
|4|`db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT)")`|Define the notes table.|
|5|`rows = [(1, "Tom's book"), (2, "preface")]`|Prepare sample rows.|
|6|`db.executemany("INSERT INTO notes VALUES (?, ?)", rows)`|Bind both fields repeatedly.|
|7|`title = "Tom's book"`|Choose a title containing a quote.|
|8|`cursor = db.execute("SELECT id FROM notes WHERE title = ?", (title,))`|Bind one search value.|
|9|`print(cursor.fetchall())`|Collect matching rows.|

**Output**

```text
[(1,)]
```

<details><summary>Main-thread line events</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 3`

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
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `executemany`　Execute one parameterized operation for multiple rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `fetchall`　Collect all remaining result rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)

## Why it works

Pass values separately so the driver binds them as data. The comma makes a one-element parameter tuple. Placeholders represent values, not table names.

## What changes in this version?

Does a different title require different SQL?　[Exercise](../exercises/083.py)

```python
import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT)")
    rows = [(1, "Tom's book"), (2, "preface")]
    db.executemany("INSERT INTO notes VALUES (?, ?)", rows)
    title = "preface"
    cursor = db.execute("SELECT id FROM notes WHERE title = ?", (title,))
    print(cursor.fetchall())
```

<details><summary>Check the change, output and explanation</summary>

```diff
@@ -7 +7 @@
-    title = "Tom's book"
+    title = "preface"
```

```text
[(2,)]
```

Only the bound value changes. The second title selects the row with ID two.

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 3`

|Line|Source|What happens|
|---:|---|---|
|1|`import sqlite3`|Load SQLite.|
|2|`from contextlib import closing`|Arrange explicit connection cleanup.|
|3|`with closing(sqlite3.connect(":memory:")) as db:`|Open a private in-memory database.|
|4|`db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT)")`|Define the notes table.|
|5|`rows = [(1, "Tom's book"), (2, "preface")]`|Prepare sample rows.|
|6|`db.executemany("INSERT INTO notes VALUES (?, ?)", rows)`|Bind both fields repeatedly.|
|7|`title = "preface"`|Only the bound value changes. The second title selects the row with ID two.|
|8|`cursor = db.execute("SELECT id FROM notes WHERE title = ?", (title,))`|Bind one search value.|
|9|`print(cursor.fetchall())`|Collect matching rows.|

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
- `=`　Evaluate the right side and bind or assign the result. [↗ 003](003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)
- `[]`　Create a list or select a key, index or slice. [↗ 015](015%20Reading%20slices%20with%20two%20boundaries.md)
- `numbers`　Unquoted numeric literals support arithmetic. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](002%20Reading%20a%20call%20from%20its%20parentheses.md)
- `executemany`　Execute one parameterized operation for multiple rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)
- `print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](001%20Who%20reads%20the%20first%20line%20of%20code.md)
- `fetchall`　Collect all remaining result rows. [↗ 083](083%20Who%20fills%20in%20SQL%20placeholders.md)

</details>

## Independent review

Bind a title containing a quote as a query parameter. Avoid concatenation.

[Workshop](../appendix/studio.md) · 082 When are query values bound?

---

[简体中文](../../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · [Contents](../SUMMARY.md) · [← 082](082%20Mapping%20a%20route%20to%20a%20handler.md) · [084 →](084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

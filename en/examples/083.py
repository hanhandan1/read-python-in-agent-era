import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE notes (id INTEGER PRIMARY KEY, title TEXT)")
    rows = [(1, "Tom's book"), (2, "preface")]
    db.executemany("INSERT INTO notes VALUES (?, ?)", rows)
    title = "Tom's book"
    cursor = db.execute("SELECT id FROM notes WHERE title = ?", (title,))
    print(cursor.fetchall())

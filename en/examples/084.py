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

import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE jobs(id TEXT PRIMARY KEY, result TEXT)")
key = "b"
with db:
    db.executemany("INSERT INTO jobs VALUES (?, ?) ON CONFLICT(id) DO NOTHING", [("a", "ok"), (key, "ok")])
print(db.execute("SELECT count(*) FROM jobs").fetchone()[0])
db.close()

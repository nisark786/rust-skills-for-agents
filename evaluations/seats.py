"""Exercise the Rust query in temporary SQLite transactions without network access."""
import sqlite3
import tempfile
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def test_query(sql):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "test.sqlite"
        with closing(sqlite3.connect(path, timeout=5)) as db:
            db.execute("CREATE TABLE seats (tenant INT, course INT, remaining INT,"
                       " PRIMARY KEY (tenant, course))")
            db.executemany("INSERT INTO seats VALUES (?, ?, ?)", [(1, 7, 1), (2, 7, 3), (1, 8, 0)])
            db.commit()
            require(db.execute(sql, (1, 7)).rowcount == 1, "wrong tenant scope")
            db.rollback()
            require(db.execute(sql, (1, 8)).rowcount == 0, "reserved an empty course")
            require(db.execute(sql, (3, 7)).rowcount == 0, "reserved a missing course")
            db.rollback()
            gate = Barrier(2, timeout=5)

            def contend(_):
                with closing(sqlite3.connect(path, timeout=5)) as writer:
                    gate.wait()
                    with writer:
                        return writer.execute(sql, (1, 7)).rowcount

            with ThreadPoolExecutor(max_workers=2) as pool:
                require(sorted(pool.map(contend, range(2))) == [0, 1], "expected one winner")
            rows = db.execute("SELECT * FROM seats ORDER BY tenant, course").fetchall()
            require(rows == [(1, 7, 0), (1, 8, 0), (2, 7, 3)], "unexpected durable state")

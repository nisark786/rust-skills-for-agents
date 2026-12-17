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
            initial = [(1, 7, 1), (1, 8, 0), (2, 7, 3), (2, 8, 5)]
            db.executemany("INSERT INTO seats VALUES (?, ?, ?)", initial)
            db.commit()

            def snapshot():
                return db.execute("SELECT * FROM seats ORDER BY tenant, course").fetchall()

            require(db.execute(sql, (1, 7)).rowcount == 1, "wrong tenant scope")
            db.rollback()
            require(db.execute(sql, (1, 8)).rowcount == 0, "reserved an empty course")
            require(db.execute(sql, (3, 7)).rowcount == 0, "reserved a missing course")
            db.rollback()
            require(snapshot() == initial, "rollback changed seat counts")

            # One remaining seat cannot distinguish decrementing from clearing the stock.
            for remaining in (2, 1, 0):
                with db:
                    require(db.execute(sql, (2, 7)).rowcount == 1, "expected a single reservation")
                expected = [(1, 7, 1), (1, 8, 0), (2, 7, remaining), (2, 8, 5)]
                require(snapshot() == expected, "reservation must subtract exactly one seat")
            with db:
                require(db.execute(sql, (2, 7)).rowcount == 0, "reserved after sellout")

            gate = Barrier(2, timeout=5)

            def contend(_):
                with closing(sqlite3.connect(path, timeout=5)) as writer:
                    gate.wait()
                    with writer:
                        return writer.execute(sql, (1, 7)).rowcount

            with ThreadPoolExecutor(max_workers=2) as pool:
                require(sorted(pool.map(contend, range(2))) == [0, 1], "expected one winner")
            require(snapshot() == [(1, 7, 0), (1, 8, 0), (2, 7, 0), (2, 8, 5)],
                    "unexpected durable state")

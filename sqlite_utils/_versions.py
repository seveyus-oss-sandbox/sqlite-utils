"""Feature checks for the version of SQLite in use."""

from __future__ import annotations

import sqlite3


def sqlite_version(conn: sqlite3.Connection) -> tuple[int, ...]:
    version = conn.execute("select sqlite_version()").fetchone()[0]
    return tuple(int(part) for part in version.split("."))


def supports_strict(conn: sqlite3.Connection) -> bool:
    "STRICT tables were added in SQLite 3.37.0"
    return sqlite_version(conn) >= (3, 37, 0)


def supports_returning(conn: sqlite3.Connection) -> bool:
    "RETURNING clauses were added in SQLite 3.35.0"
    return sqlite_version(conn) >= (3, 35, 0)

import sqlite3
from .config import DB_PATH
from .decorators import log_calls


class Repository:
    def __init__(self, table, columns):
        self.table, self.columns = table, columns
        cols = ", ".join(f"{k} {v}" for k, v in columns.items())
        with self._conn() as c:
            c.execute(
                f"CREATE TABLE IF NOT EXISTS {table} "
                f"(id INTEGER PRIMARY KEY AUTOINCREMENT, {cols})"
            )

    def _conn(self):
        c = sqlite3.connect(DB_PATH)
        c.row_factory = sqlite3.Row
        return c

    @log_calls
    def create(self, **data):
        keys = ", ".join(data)
        marks = ", ".join("?" * len(data))
        with self._conn() as c:
            return c.execute(
                f"INSERT INTO {self.table} ({keys}) VALUES ({marks})",
                tuple(data.values()),
            ).lastrowid

    def all(self):
        with self._conn() as c:
            return [dict(r) for r in c.execute(f"SELECT * FROM {self.table}")]

    def get(self, id):
        with self._conn() as c:
            r = c.execute(
                f"SELECT * FROM {self.table} WHERE id=?", (id,)
            ).fetchone()
            return dict(r) if r else None

    @log_calls
    def update(self, id, **data):
        sets = ", ".join(f"{k}=?" for k in data)
        with self._conn() as c:
            c.execute(
                f"UPDATE {self.table} SET {sets} WHERE id=?",
                (*data.values(), id),
            )

    @log_calls
    def delete(self, id):
        with self._conn() as c:
            c.execute(f"DELETE FROM {self.table} WHERE id=?", (id,))


students = Repository(
    "students", {"name": "TEXT", "email": "TEXT", "course": "TEXT"}
)
employees = Repository(
    "employees", {"name": "TEXT", "department": "TEXT", "salary": "REAL"}
)
import sqlite3
import unittest
from pathlib import Path

class SchemaTests(unittest.TestCase):
    def test_schema_idempotent_and_defaults(self):
        schema = (Path(__file__).resolve().parents[1] / "contracts/schema.sql").read_text()
        with sqlite3.connect(":memory:") as db:
            db.executescript(schema)
            db.execute("INSERT INTO todos(title) VALUES (?)", ("example",))
            db.executescript(schema)
            self.assertEqual(db.execute("SELECT id,title,status FROM todos").fetchall(),
                             [(1, "example", "pending")])
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO todos(title,status) VALUES (?,?)", ("bad", "unknown"))

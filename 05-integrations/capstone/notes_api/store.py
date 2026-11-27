"""Postgres storage for notes (the source of truth)."""

import psycopg
from psycopg.rows import dict_row

SCHEMA = """
CREATE TABLE IF NOT EXISTS py_notes (
    id         serial PRIMARY KEY,
    title      text NOT NULL,
    body       text NOT NULL DEFAULT '',
    created_at timestamptz NOT NULL DEFAULT now()
)"""


class NoteStore:
    def __init__(self, url):
        # autocommit: every statement is its own transaction, enough for single-row CRUD
        self.conn = psycopg.connect(url, connect_timeout=3, autocommit=True, row_factory=dict_row)
        self.conn.execute(SCHEMA)
        self.queries = 0  # how often we actually hit the database

    def _run(self, sql, params=()):
        self.queries += 1
        return self.conn.execute(sql, params)

    def create(self, title, body):
        return self._run("INSERT INTO py_notes (title, body) VALUES (%s, %s) "
                         "RETURNING id, title, body, created_at", (title, body)).fetchone()

    def get(self, note_id):
        return self._run("SELECT id, title, body, created_at FROM py_notes WHERE id = %s",
                         (note_id,)).fetchone()

    def list(self):
        return self._run("SELECT id, title FROM py_notes ORDER BY id").fetchall()

    def update(self, note_id, title, body):
        return self._run("UPDATE py_notes SET title = %s, body = %s WHERE id = %s "
                         "RETURNING id, title, body, created_at", (title, body, note_id)).fetchone()

    def delete(self, note_id):
        return self._run("DELETE FROM py_notes WHERE id = %s", (note_id,)).rowcount == 1

    def drop(self):
        self.conn.execute("DROP TABLE IF EXISTS py_notes")
        self.conn.close()

"""
Topic: postgres_crud | Concept: database | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/database/postgres_crud.py
Needs: docker compose -f 05-integrations/compose.yaml up -d --wait

Explore:
* psycopg 3: connect with a URL, cursors, `with` blocks commit on success
* ALWAYS pass values as parameters (%s), never with f-strings: SQL injection
* INSERT ... RETURNING gets generated ids back in one round trip
* executemany for batches; fetchone / fetchall / iterate the cursor
* row_factory=dict_row returns dicts instead of tuples
"""

import os
import sys

try:
    import psycopg
    from psycopg.rows import dict_row
except ImportError:
    sys.exit("psycopg is not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://learning:learning@127.0.0.1:55432/learning")


def connect():
    try:
        return psycopg.connect(DATABASE_URL, connect_timeout=3, row_factory=dict_row)
    except psycopg.OperationalError:
        sys.exit("Postgres is not reachable: run docker compose -f 05-integrations/compose.yaml up -d --wait")


def main() -> None:
    print("Topic: Postgres CRUD with psycopg 3")
    with connect() as conn:
        conn.execute("DROP TABLE IF EXISTS py_customers")
        conn.execute("""
            CREATE TABLE py_customers (
                id      serial PRIMARY KEY,
                name    text NOT NULL,
                city    text NOT NULL,
                balance numeric(10, 2) NOT NULL DEFAULT 0
            )""")

        # CREATE
        row = conn.execute(
            "INSERT INTO py_customers (name, city, balance) VALUES (%s, %s, %s) RETURNING id",
            ("Asha", "Pune", 120.50)).fetchone()
        print(f"inserted Asha with id {row['id']}")
        with conn.cursor() as cur:
            cur.executemany(
                "INSERT INTO py_customers (name, city, balance) VALUES (%s, %s, %s)",
                [("Ben", "Austin", 80), ("Chen", "Pune", 310.25), ("Dara", "Leeds", 0)])
            print(f"executemany inserted 3 more rows")

        # READ
        rows = conn.execute("SELECT id, name, city, balance FROM py_customers ORDER BY id").fetchall()
        for r in rows:
            print(f"  {r['id']}  {r['name']:<5} {r['city']:<7} {r['balance']:>8}")

        city = "Pune'; DROP TABLE py_customers; --"  # a hostile value is harmless as a parameter
        hits = conn.execute("SELECT count(*) AS n FROM py_customers WHERE city = %s", (city,)).fetchone()
        print(f"parameterised query with a hostile string matched {hits['n']} rows (table still exists)")

        # UPDATE
        cur = conn.execute("UPDATE py_customers SET balance = balance + %s WHERE city = %s", (10, "Pune"))
        print(f"gave Pune customers +10: {cur.rowcount} rows updated")

        # DELETE
        cur = conn.execute("DELETE FROM py_customers WHERE balance = 0")
        print(f"deleted customers with zero balance: {cur.rowcount} row")

        total = conn.execute("SELECT count(*) AS n, sum(balance) AS total FROM py_customers").fetchone()
        print(f"now {total['n']} customers, total balance {total['total']}")
        assert total["n"] == 3

        conn.execute("DROP TABLE py_customers")
    print("cleaned up (table dropped)")


if __name__ == "__main__":
    main()

"""
Topic: transactions | Concept: database | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/database/transactions.py
Needs: docker compose -f 05-integrations/compose.yaml up -d --wait

Explore:
* A transaction is all-or-nothing: COMMIT keeps every change, ROLLBACK none
* psycopg: `with conn.transaction():` commits on success, rolls back on exception
* Nested conn.transaction() blocks become SAVEPOINTs
* CHECK constraints make the database refuse bad data
* SELECT ... FOR UPDATE locks rows you are about to change
"""

import os
import sys
from decimal import Decimal

try:
    import psycopg
except ImportError:
    sys.exit("psycopg is not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://learning:learning@127.0.0.1:55432/learning")


class InsufficientFunds(Exception):
    pass


def transfer(conn, src, dst, amount):
    with conn.transaction():
        (balance,) = conn.execute(
            "SELECT balance FROM py_accounts WHERE name = %s FOR UPDATE", (src,)).fetchone()
        # credit first, so a failed transfer has a real change to roll back
        conn.execute("UPDATE py_accounts SET balance = balance + %s WHERE name = %s", (amount, dst))
        if balance < amount:
            raise InsufficientFunds(f"{src} has {balance}, needs {amount}")
        conn.execute("UPDATE py_accounts SET balance = balance - %s WHERE name = %s", (amount, src))


def balances(conn):
    return dict(conn.execute("SELECT name, balance FROM py_accounts ORDER BY name").fetchall())


def main() -> None:
    print("Topic: transactions")
    try:
        conn = psycopg.connect(DATABASE_URL, connect_timeout=3, autocommit=True)
    except psycopg.OperationalError:
        sys.exit("Postgres is not reachable: run docker compose -f 05-integrations/compose.yaml up -d --wait")
    with conn:
        conn.execute("DROP TABLE IF EXISTS py_accounts")
        conn.execute("CREATE TABLE py_accounts (name text PRIMARY KEY, balance numeric(10,2) "
                     "NOT NULL CHECK (balance >= 0))")
        conn.execute("INSERT INTO py_accounts VALUES ('alice', 100), ('bob', 50)")
        print(f"start:                      {balances(conn)}")

        transfer(conn, "alice", "bob", Decimal("30"))
        print(f"alice -> bob 30 (commit):   {balances(conn)}")

        try:
            transfer(conn, "bob", "alice", Decimal("500"))
        except InsufficientFunds as err:
            print(f"bob -> alice 500 rolled back ({err}): {balances(conn)}")
        assert balances(conn) == {"alice": Decimal("70.00"), "bob": Decimal("80.00")}

        try:
            conn.execute("UPDATE py_accounts SET balance = -1 WHERE name = 'alice'")
        except psycopg.errors.CheckViolation:
            print("setting a negative balance -> CheckViolation from the database")

        with conn.transaction():
            conn.execute("UPDATE py_accounts SET balance = balance + 1 WHERE name = 'alice'")
            try:
                with conn.transaction():  # SAVEPOINT
                    conn.execute("UPDATE py_accounts SET balance = balance + 1000 WHERE name = 'bob'")
                    raise RuntimeError("undo only the inner block")
            except RuntimeError:
                pass
        print(f"savepoint: outer +1 kept, inner +1000 undone: {balances(conn)}")
        assert balances(conn) == {"alice": Decimal("71.00"), "bob": Decimal("80.00")}

        conn.execute("DROP TABLE py_accounts")
    print("cleaned up (table dropped)")


if __name__ == "__main__":
    main()

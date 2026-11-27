"""
Topic: sqlite_basics | Concept: database | Stage: 05-integrations
Run:   python3 05-integrations/database/sqlite_basics.py   (stdlib only, no services)

Explore:
* sqlite3 ships with Python: a full SQL database in one file or in memory
* Placeholders are ? (or :name), never string formatting
* `with conn:` commits on success and rolls back on an exception
* row_factory = sqlite3.Row gives column access by name
* Good for tests, prototypes, local tools; Postgres for multi-user servers
"""

import sqlite3


def main() -> None:
    print("Topic: SQLite (in memory)")
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE readings (id INTEGER PRIMARY KEY, meter TEXT, kwh REAL, day TEXT)")
    data = [("M1", 12.5, "2026-11-01"), ("M1", 10.1, "2026-11-02"),
            ("M2", 30.0, "2026-11-01"), ("M2", 28.4, "2026-11-02"), ("M3", 5.2, "2026-11-01")]
    with conn:
        conn.executemany("INSERT INTO readings (meter, kwh, day) VALUES (?, ?, ?)", data)
    print(f"inserted {len(data)} readings")

    for row in conn.execute("SELECT meter, count(*) AS n, round(sum(kwh), 1) AS total "
                            "FROM readings GROUP BY meter ORDER BY total DESC"):
        print(f"  {row['meter']}: {row['n']} readings, {row['total']} kWh")

    try:
        with conn:
            conn.execute("DELETE FROM readings WHERE meter = :m", {"m": "M1"})
            raise RuntimeError("something failed mid-transaction")
    except RuntimeError:
        pass
    (left,) = conn.execute("SELECT count(*) FROM readings WHERE meter = 'M1'").fetchone()
    print(f"delete rolled back, M1 still has {left} readings")
    assert left == 2
    conn.close()


if __name__ == "__main__":
    main()

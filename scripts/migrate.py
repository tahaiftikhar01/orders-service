"""Apply SQL files in migrations/ in filename order, once each."""
import os
import pathlib

import psycopg

MIGRATIONS = pathlib.Path(__file__).resolve().parent.parent / "migrations"


def main() -> None:
    with psycopg.connect(os.environ["DATABASE_URL"], autocommit=False) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS schema_migrations "
            "(name text PRIMARY KEY, applied_at timestamptz NOT NULL DEFAULT now())"
        )
        applied = {r[0] for r in conn.execute("SELECT name FROM schema_migrations")}
        conn.commit()
        for path in sorted(MIGRATIONS.glob("*.sql")):
            if path.name in applied:
                continue
            print(f"applying {path.name}")
            with conn.transaction():
                conn.execute(path.read_text())
                conn.execute("INSERT INTO schema_migrations (name) VALUES (%s)", (path.name,))


if __name__ == "__main__":
    main()

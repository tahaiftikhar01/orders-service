import os

from psycopg_pool import ConnectionPool

POOL_SIZE = int(os.environ.get("DB_POOL_SIZE", "10"))


def _conninfo() -> str:
    return (
        f"host={os.environ['DB_HOST']} dbname={os.environ['DB_NAME']} "
        f"user={os.environ['DB_USER']} password={os.environ['DB_PASSWORD']} "
        "sslmode=require connect_timeout=5"
    )


# Fixed-size pool: each task keeps POOL_SIZE connections open from startup.
pool = ConnectionPool(
    _conninfo(),
    min_size=POOL_SIZE,
    max_size=POOL_SIZE,
    open=False,
    timeout=10,
)

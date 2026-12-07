from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .config import load_settings
from .db import pool

settings: dict = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings.update(load_settings())
    pool.open(wait=True, timeout=30)
    yield
    pool.close()


app = FastAPI(lifespan=lifespan)


class OrderIn(BaseModel):
    customer_email: str
    amount_cents: int
    currency: str = "EUR"


@app.get("/health")
def health():
    with pool.connection() as conn:
        conn.execute("SELECT 1")
    return {"status": "ok"}


@app.post("/orders", status_code=201)
def create_order(order: OrderIn):
    if order.amount_cents > settings.get("max_order_cents", 500_000):
        raise HTTPException(status_code=422, detail="amount over limit")
    with pool.connection() as conn:
        row = conn.execute(
            "INSERT INTO orders (customer_email, amount_cents, currency, status) "
            "VALUES (%s, %s, %s, 'pending') RETURNING id",
            (order.customer_email, order.amount_cents, order.currency.upper()),
        ).fetchone()
    return {"id": row[0], "status": "pending"}


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    with pool.connection() as conn:
        row = conn.execute(
            "SELECT id, customer_email, amount_cents, status, created_at, currency "
            "FROM orders WHERE id = %s",
            (order_id,),
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="order not found")
    return {
        "id": row[0],
        "customer_email": row[1],
        "amount_cents": row[2],
        "status": row[3],
        "created_at": row[4].isoformat(),
        "currency": row[5],
    }

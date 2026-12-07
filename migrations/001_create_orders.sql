CREATE TABLE orders (
    id             bigserial PRIMARY KEY,
    customer_email text        NOT NULL,
    amount_cents   integer     NOT NULL CHECK (amount_cents > 0),
    status         text        NOT NULL DEFAULT 'pending',
    created_at     timestamptz NOT NULL DEFAULT now()
);

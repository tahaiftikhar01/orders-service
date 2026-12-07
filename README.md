# orders-service

Order API for the checkout flow. FastAPI on ECS Fargate behind an ALB, Postgres on RDS, app config in S3.

## Layout

- `app/` API code
- `migrations/` SQL migrations, applied in order by `scripts/migrate.py`
- `infra/` Terraform for the prod environment (eu-central-1)
- `.github/workflows/deploy.yml` builds the image, runs migrations, then applies Terraform, which rolls the ECS service

## Local run

```bash
pip install -r app/requirements.txt
export DB_HOST=localhost DB_NAME=orders DB_USER=orders_app DB_PASSWORD=dev DB_POOL_SIZE=2
export CONFIG_BUCKET=orders-config-dev CONFIG_KEY=api/app.yaml
uvicorn app.main:app --port 8080
```

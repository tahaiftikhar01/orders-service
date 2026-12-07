import os

import boto3
import yaml


def load_settings() -> dict:
    bucket = os.environ["CONFIG_BUCKET"]
    key = os.environ.get("CONFIG_KEY", "api/app.yaml")
    body = boto3.client("s3").get_object(Bucket=bucket, Key=key)["Body"].read()
    return yaml.safe_load(body) or {}

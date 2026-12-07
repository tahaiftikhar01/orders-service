terraform {
  required_version = ">= 1.6"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.60"
    }
  }

  backend "s3" {
    bucket = "orders-tfstate-prod"
    key    = "orders-service/prod.tfstate"
    region = "eu-central-1"
  }
}

provider "aws" {
  region = var.region

  default_tags {
    tags = {
      service     = "orders"
      environment = var.environment
      managed_by  = "terraform"
    }
  }
}

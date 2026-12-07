variable "region" {
  type    = string
  default = "eu-central-1"
}

variable "environment" {
  type    = string
  default = "prod"
}

variable "image_tag" {
  type        = string
  description = "Git SHA of the image to deploy"
}

variable "certificate_arn" {
  type = string
}

variable "db_instance_class" {
  type    = string
  default = "db.t4g.medium"
}

variable "db_username" {
  type    = string
  default = "orders_app"
}

variable "db_password" {
  type      = string
  sensitive = true
}

variable "db_pool_size" {
  type        = number
  description = "Database connections held by each API task"
  default     = 10
}

variable "api_desired_count" {
  type    = number
  default = 3
}

variable "api_min_count" {
  type    = number
  default = 3
}

variable "api_max_count" {
  type    = number
  default = 6
}

resource "aws_db_subnet_group" "orders" {
  name       = "orders-${var.environment}"
  subnet_ids = [aws_subnet.private_a.id, aws_subnet.private_b.id]
}

resource "aws_db_parameter_group" "orders" {
  name   = "orders-pg16"
  family = "postgres16"

  parameter {
    name         = "max_connections"
    value        = "150"
    apply_method = "pending-reboot"
  }

  parameter {
    name  = "log_min_duration_statement"
    value = "500"
  }
}

resource "aws_db_instance" "orders" {
  identifier                = "orders-${var.environment}"
  engine                    = "postgres"
  engine_version            = "16.4"
  instance_class            = var.db_instance_class
  allocated_storage         = 50
  storage_type              = "gp3"
  storage_encrypted         = true
  db_name                   = "orders"
  username                  = var.db_username
  password                  = var.db_password
  db_subnet_group_name      = aws_db_subnet_group.orders.name
  parameter_group_name      = aws_db_parameter_group.orders.name
  vpc_security_group_ids    = [aws_security_group.db.id]
  multi_az                  = true
  backup_retention_period   = 7
  deletion_protection       = true
  skip_final_snapshot       = false
  final_snapshot_identifier = "orders-${var.environment}-final"
}

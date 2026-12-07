output "alb_dns_name" {
  value = aws_lb.api.dns_name
}

output "db_address" {
  value = aws_db_instance.orders.address
}

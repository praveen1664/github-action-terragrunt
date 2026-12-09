variable "var1" {
  description = "This is a variable in stack-a"
  type        = string
}

variable "var2" {
  description = "This is a variable in stack-a"
  type        = string
}

output "var1" {
  value = var.var1
}

output "var2" {
  value = var.var2
}
# Terraform Variables

variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "production"
  validation {
    condition     = contains(["development", "staging", "production"], var.environment)
    error_message = "Must be development, staging, or production."
  }
}

variable "db_instance_class" {
  description = "RDS instance class"
  type        = string
  default     = "db.t3.micro"
}

variable "ecs_task_cpu" {
  description = "ECS task CPU"
  type        = string
  default     = "256"
}

variable "ecs_task_memory" {
  description = "ECS task memory"
  type        = string
  default     = "512"
}

variable "ecs_desired_count" {
  description = "ECS desired task count"
  type        = number
  default     = 2
}

variable "container_port_backend" {
  description = "Backend container port"
  type        = number
  default     = 8000
}

variable "container_port_frontend" {
  description = "Frontend container port"
  type        = number
  default     = 3000
}

variable "app_image_backend" {
  description = "Backend Docker image"
  type        = string
  default     = "traffic-backend:latest"
}

variable "app_image_frontend" {
  description = "Frontend Docker image"
  type        = string
  default     = "traffic-frontend:latest"
}

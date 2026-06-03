variable "aws_region" {
  description = "AWS region to deploy resources"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Project name used for resource naming"
  type        = string
  default     = "automation-app"
}

variable "container_image" {
  description = "Docker image to deploy"
  type        = string
  default     = "automation-app"
}

variable "container_tag" {
  description = "Docker image tag"
  type        = string
  default     = "latest"
}

variable "desired_count" {
  description = "Number of ECS task replicas"
  type        = number
  default     = 2
}

variable "cpu" {
  description = "CPU units for Fargate task"
  type        = string
  default     = "256"
}

variable "memory" {
  description = "Memory for Fargate task (MiB)"
  type        = string
  default     = "512"
}

variable "vpc_id" {
  description = "VPC ID for the ECS service"
  type        = string
}

variable "subnet_ids" {
  description = "Subnet IDs for the ECS service"
  type        = list(string)
}

variable "database_url" {
  description = "Database connection string"
  type        = string
  default     = "sqlite:///./automation.db"
}

variable "log_level" {
  description = "Application log level"
  type        = string
  default     = "INFO"
}

variable "log_retention_days" {
  description = "CloudWatch log retention in days"
  type        = number
  default     = 30
}

variable "enable_scheduling" {
  description = "Enable scheduled task execution"
  type        = bool
  default     = true
}

variable "cors_origins" {
  description = "Allowed CORS origins"
  type        = string
  default     = "http://localhost:3000"
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default = {
    Project     = "automation-app"
    ManagedBy   = "terraform"
    Environment = "production"
  }
}

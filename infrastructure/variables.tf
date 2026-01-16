variable "aws_region" {
  description = "AWS Region to deploy resources"
  default     = "us-east-1"
}

variable "project_name" {
  description = "Name of the project"
  default     = "mvp-starter"
}

variable "environment" {
  description = "Status of the environment (dev/prod)"
  default     = "dev"
}

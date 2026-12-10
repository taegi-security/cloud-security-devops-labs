variable "region" {
  description = "AWS region"
  type        = string
  default     = "ap-northeast-2"
}

variable "ami_id" {
  description = "AMI ID for Kubernetes nodes"
  type        = string
  default     = "ami-03ff09c4b716e6425"
}

variable "admin_cidr" {
  description = "Admin IP CIDR allowed for SSH and K8s API access"
  type        = string
  default     = "0.0.0.0/0"
}

variable "key_name" {
  description = "AWS EC2 key pair name"
  type        = string
}

variable "public_key_path" {
  description = "Local path to SSH public key"
  type        = string
}

terraform {
  required_version = ">= 1.8.0, < 2.0.0"

  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "2.38.0"
    }
  }
}

variable "kubeconfig_path" {
  type        = string
  description = "Path to the operator-managed kubeconfig."
}

variable "kube_context" {
  type        = string
  description = "Exact, reviewed Kubernetes context for this environment."
  validation {
    condition     = length(trimspace(var.kube_context)) > 0
    error_message = "Specify an explicit kube-context."
  }
}

provider "kubernetes" {
  config_path    = var.kubeconfig_path
  config_context = var.kube_context
}

module "namespace" {
  source      = "../../modules/namespace"
  name        = "demo-stage"
  environment = "stage"
}

output "namespace" {
  value = module.namespace.name
}

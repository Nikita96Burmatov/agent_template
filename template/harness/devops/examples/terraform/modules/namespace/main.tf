terraform {
  required_providers {
    kubernetes = {
      source = "hashicorp/kubernetes"
    }
  }
}

variable "name" {
  type        = string
  description = "Namespace name."
}

variable "environment" {
  type        = string
  description = "Environment label."
}

resource "kubernetes_namespace_v1" "this" {
  metadata {
    name = var.name
    labels = {
      "app.kubernetes.io/part-of"   = "devops-demo"
      "harness.example/environment" = var.environment
    }
  }

  lifecycle {
    prevent_destroy = true
  }
}

output "name" {
  value = kubernetes_namespace_v1.this.metadata[0].name
}

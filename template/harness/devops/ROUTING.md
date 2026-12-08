# DevOps skill routing

Assign role `devops` for infrastructure requests. Task contract must select relevant role skills from registry and exact allowed paths from policy. Read the applicable SKILL.md before execution. Use existing role-devops-build-validation, ci-design, environment-readiness as appropriate.

- jenkins-pipeline: `role-devops-jenkins-pipeline`
- gitlab-pipeline: `role-devops-gitlab-pipeline`
- helm-release: `role-devops-helm-release`
- k8s-platform: `role-devops-k8s-platform`
- terraform-iac: `role-devops-terraform-iac`
- istio-routing: `role-devops-istio-routing`
- nginx-multicluster: `role-devops-nginx-multicluster`
- vault-integration: `role-devops-vault-integration`

Only local checks; use the engine allowlist for existing npm checks. New infrastructure checks require separate reviewed policy configuration (no broad shell allowlist); otherwise report NOT_RUN, or use native mode for approved local validation. No live deployment by default.


- Ansible NGINX installation/configuration/TLS delivery/rotation: `role-devops-ansible-nginx-tls` **and** `role-devops-nginx-multicluster` (mandatory for NGINX edge tasks); add Vault skill when applicable. Example: `harness/devops/examples/ansible/`.

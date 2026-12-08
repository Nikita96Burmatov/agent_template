# DevOps stack

Существующие версии не меняются. Определи фактические версии Jenkins/controller/plugins, GitLab/server/runner, Kubernetes, Helm, Terraform/providers, Istio, NGINX, Vault, Docker/Compose, Ansible, Python и Keycloak до генерации. Используй существующие lock files и pinned images. Новые версии согласуй, не используй latest как стандарт.

| Слой | Технологии | Артефакт |
|---|---|---|
| CI/CD | Jenkins Declarative / Shared Library, GitLab CI | Jenkinsfile, .gitlab-ci.yml |
| Build | Docker, Compose | Dockerfile, compose.yaml |
| Delivery | Kubernetes, Helm | manifests, chart, values, release handoff |
| IaC | Terraform, Ansible | modules, environment roots, roles |
| Mesh | Istio | Gateway, VirtualService, DestinationRule, mTLS |
| Edge | NGINX | upstream clusters, TLS/SNI, failover |
| Secrets | HashiCorp Vault | ACL, auth mapping, injector/CSI plan |
| Identity | Keycloak | OIDC |
| Validation | Python, OpenSpec | tests, requirements, evidence |

## Official references
- https://docs.gitlab.com/ci/yaml/
- https://www.jenkins.io/doc/book/pipeline/syntax/
- https://helm.sh/docs/
- https://kubernetes.io/docs/
- https://developer.hashicorp.com/terraform/docs
- https://istio.io/latest/docs/ops/diagnostic-tools/istioctl-analyze/
- https://nginx.org/en/docs/http/ngx_http_proxy_module.html
- https://developer.hashicorp.com/vault/docs/deploy/kubernetes/injector/annotations


## v6.1 Ansible edge standard
NGINX is managed through Ansible roles, inventory, variables, Jinja2 templates and handlers. Reference supports dedicated Debian/Ubuntu systemd edge hosts; adapt and validate for other platforms. Use ansible-core, OpenSSL, SSH with verified host keys, protected controller certificate files and versioned release directories. Keep package versions and CA trust aligned with the target environment. No real credentials in source control. Use HashiCorp Vault PKI/approved CA for certificate issuance when selected; fetching credentials and deployment are operator actions, not automatic Harness checks.

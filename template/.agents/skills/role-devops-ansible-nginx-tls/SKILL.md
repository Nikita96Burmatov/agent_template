---
name: role-devops-ansible-nginx-tls
description: Design Ansible-managed NGINX installation, multi-cluster configuration, TLS certificate delivery and rotation for assigned DevOps tasks.
---
# Ansible NGINX TLS
## Inputs
Read approved OpenSpec, task contract, STACK.md, ROUTING.md and role-devops-nginx-multicluster. Identify OS, nginx edition/package/service, dedicated vs shared edge, SSH and privilege model, inventory groups, DNS, cluster ingress endpoints, TLS termination, SAN/SNI, CA trust, certificate source and rotation/rollback policy. Do not invent infrastructure facts.
## Procedure
1. Use inventory/group_vars, a reusable role with defaults/tasks/templates/handlers and a serial playbook. Prepare files under ansible/ within the approved scope. Prefer FQCN modules, idempotent package/file/template/service operations, and validated inputs. Review OS paths, SELinux and package repository/version policy; reference supports dedicated Debian/Ubuntu edges only.
2. Install nginx and openssl via approved repositories. Avoid unapproved upgrades. Configure both Kubernetes ingress shoulders, active-active weights or active-passive backup, bounded retries, timeouts, Host/SNI and verified upstream TLS. Do not retry non-idempotent requests explicitly. Assess sessions, DNS refresh, passive health and edge redundancy.
3. Deliver fullchain, private key and upstream CA from protected controller paths provisioned by an authorized operator (Vault PKI or other approved PKI). Never fetch live secrets, log key contents, commit PEMs or include them in context/memory. Use no_log and diff:false for transfer; root-only directory and key permissions. Distinguish Ansible Vault encryption from HashiCorp Vault. Do not disable upstream verification.
4. Use a new immutable certificate release ID for rotation; verify expiry, hostname and key/cert compatibility before activating. Use nginx -t against a complete candidate config before atomic template replacement; handler validates active config before graceful reload. Retain previous release for reviewed rollback. Never overwrite live key material. Review service start and package install side effects.
5. Produce local syntax/lint evidence when available; run nginx -t, check mode, idempotence and end-to-end TLS/failover checks only in approved target/lab. Never claim remote verification based on YAML parsing alone. No deployment by default.
## Output
Return paths, selected skills, OS/tool versions or unknowns, validation results, TLS trust assumptions, rotation/rollback runbook and blockers. Mark unavailable tools NOT_RUN.
## References
- harness/devops/examples/ansible/README.md
- https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/template_module.html
- https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_handlers.html
- https://nginx.org/en/docs/http/ngx_http_proxy_module.html

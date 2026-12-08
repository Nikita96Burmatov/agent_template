---
name: role-devops-vault-integration
description: "HashiCorp Vault authentication, KV v2, policies и workload secrets. Применяй при соответствующей DevOps задаче."
---

# HashiCorp Vault authentication, KV v2, policies и workload secrets

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: vault/, harness/devops/vault.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Уточни Vault version/edition, namespace (если поддерживается), HTTPS CA, auth mount, secret engine/mount/path, identity, TTL, ротацию и границы среды. Не проси root token, unseal keys или реальные значения.
2. Для Kubernetes используй bound ServiceAccount/namespace и отдельный auth mount на кластер при необходимости; предпочитай Vault Agent Injector или согласованный CSI/External Secrets. Для GitLab — JWT/OIDC с bound audience/project/ref; Jenkins — согласованный plugin или короткоживущий AppRole/JWT через credential store.
3. Для KV v2 ACL используй mount/data/path для чтения и metadata только если нужно. Создай минимальную HCL policy; не включай wildcard на весь mount. Раздели identities CI и runtime.
4. Подготовь manifests/annotations и policy, проверь YAML/HCL статически. vault policy write, auth config, role write, secret read/write и rotation — только защищённый оператор после согласования. Не логируй вывод секретов; не сохраняй их в Kubernetes manifests, state или CI artifacts.
5. Верни paths без значений, auth flow, TTL/renewal, проверку CA и критерии отказа при истечении credentials.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

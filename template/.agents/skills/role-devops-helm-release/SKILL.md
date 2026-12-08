---
name: role-devops-helm-release
description: "Helm chart, release и Kubernetes manifests. Применяй при соответствующей DevOps задаче."
---

# Helm chart, release и Kubernetes manifests

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: helm/, kubernetes/, standards/kubernetes.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Определи ownership ресурсов: Helm или Kustomize/Terraform, но не несколько контроллеров одновременно. Уточни kube version, release name, namespace и contexts.
2. Создай Chart.yaml, values.yaml, schema, templates, environment overrides; валидируй image digest, labels/selectors, probes, requests/limits, securityContext, service account, rollout strategy. Не включай реальные secrets.
3. Для каждой среды выполни helm lint --strict и helm template с fixture digest; проверь manifests через доступный kubeconform со схемами CRD или локальный render. Не называй render проверкой admission.
4. Подготовь команды helm upgrade --install, --wait, --timeout и rollback как инструкцию оператору, не выполняй. Проверь совместимость Helm версии и требования CRDs.
5. Верни chart, values, rendered artifact без секретов, digest, namespace, критерии rollback/readiness и фактические проверки.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

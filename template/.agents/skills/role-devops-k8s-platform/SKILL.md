---
name: role-devops-k8s-platform
description: "Kubernetes workload, services, policies и контексты. Применяй при соответствующей DevOps задаче."
---

# Kubernetes workload, services, policies и контексты

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: kubernetes/, helm/, standards/kubernetes.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Сверь версию API и CRDs, context/namespace, ingress gateway, cluster domain, resource quotas, network policies и ownership.
2. Подготовь Deployment/Service/ServiceAccount, минимальные права, readiness/liveness/startup по потребности, PDB/HPA по требованиям, topology spread и graceful termination. Не используй cluster-admin или privileged без отдельного решения.
3. Проверь selectors, service ports/targetPorts, DNS, probes, ресурсовые лимиты и стратегию rollout. Локально рендери kustomize/Helm; server-side dry run только с согласованием.
4. Опиши наблюдаемость, readiness и rollback. Не выполняй kubectl apply/delete/rollout restart или переключение контекста удалённой среды.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

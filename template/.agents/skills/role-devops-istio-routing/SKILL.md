---
name: role-devops-istio-routing
description: "Istio Gateway, VirtualService, DestinationRule и mTLS. Применяй при соответствующей DevOps задаче."
---

# Istio Gateway, VirtualService, DestinationRule и mTLS

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: istio/, helm/, standards/istio.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Выясни Istio version, sidecar/ambient, topology, ingress gateway selectors, trust domain, certificate ownership и namespace. Не смешивай Gateway API и Istio Gateway без решения.
2. Подготовь Gateway → VirtualService → Service, DestinationRule при необходимости, PeerAuthentication и AuthorizationPolicy; проверь hosts/SNI, exportTo, ports, subsets labels и TLS mode. Не отключай mTLS для исправления маршрута.
3. Учитывай cross-cluster service discovery и east-west gateway только при явном multicluster mesh. Для независимых кластеров внешняя балансировка ведёт на ingress gateway каждого кластера.
4. Выполни локальный render и istioctl analyze --use-kube=false по комплекту manifests при наличии подходящей версии; live analyze только с разрешением. Опиши route/503/TLS диагностику и rollback.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

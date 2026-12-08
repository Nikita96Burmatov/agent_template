---
name: role-devops-nginx-multicluster
description: "NGINX edge load balancing между независимыми Kubernetes кластерами. Применяй при соответствующей DevOps задаче."
---

# NGINX edge load balancing между независимыми Kubernetes кластерами

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: nginx/, standards/nginx.md, harness/devops/MULTICLUSTER_RU.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Запроси DNS/IP каждого ingress gateway, веса плеч, режим active-active/active-passive, общий public host, upstream SNI, CA, TLS termination, health endpoint, session affinity и RTO. Не направляй edge proxy на ClusterIP удалённого кластера.
2. Раздели edge NGINX и локальный compose proxy. Для HTTPS upstream включи proxy_ssl_verify, proxy_ssl_server_name и proxy_ssl_name; Host должен совпадать с Istio Gateway/VirtualService. Настрой upstream weights/backup, passive max_fails/fail_timeout, bounded timeouts и request ID.
3. Учитывай DNS refresh: статические upstream имена требуют контролируемого reload либо совместимой конфигурации resolver/resolve. OSS NGINX passive health checks не гарантируют проверку readiness; active health checks требуют отдельного механизма.
4. Не включай non_idempotent retries. Проверь failover для GET, исключи повтор небезопасных запросов, проверь TLS/SNI и деградацию при отказе обоих кластеров. Для stateful приложения согласуй данные и sticky sessions отдельно.
5. Подготовь конфигурацию, nginx -t в изолированном окружении с тестовыми DNS/CA, план smoke/failover и операторский reload; не меняй production upstream.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

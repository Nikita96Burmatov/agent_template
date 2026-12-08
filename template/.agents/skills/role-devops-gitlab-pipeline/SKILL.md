---
name: role-devops-gitlab-pipeline
description: "GitLab CI/CD pipelines и runner isolation. Применяй при соответствующей DevOps задаче."
---

# GitLab CI/CD pipelines и runner isolation

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: .gitlab-ci.yml, Jenkinsfile, harness/devops/gitlab.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Уточни executor, tags, protected refs, доступные images и правила MR/branch/tag. Не предполагай наличие Docker socket или DinD.
2. Используй workflow:rules, stages, needs, artifacts с ограниченным retention; избегай двойных pipelines. Разделяй build/test и release; используй immutable image digest в release handoff.
3. Не помещай credentials в YAML, cache или artifacts; для Vault предпочитай scoped GitLab ID tokens с audience и коротким TTL. Проверь claims и привязку protected refs.
4. Сверь jobs с Jenkins по критериям качества, но не запускай два независимых деплоя одного релиза. Проверь YAML и GitLab CI Lint на разрешённом сервере.
5. Верни .gitlab-ci.yml, требования к runner, правила защиты, фактические exit codes и пропуски.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

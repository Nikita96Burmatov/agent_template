---
name: role-devops-jenkins-pipeline
description: "Jenkins declarative pipelines и Shared Libraries. Применяй при соответствующей DevOps задаче."
---

# Jenkins declarative pipelines и Shared Libraries

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: Jenkinsfile, jenkins/README.md, standards/jenkins.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Уточни тип агента, плагины, credential IDs (не значения), registry, Git revision и условия веток. Сверь существующую shared library и её версию.
2. Подготовь stages checkout → lint/test → build → smoke → evidence; публикацию и deploy вынеси в защищённый процесс. Используй timeout, disableConcurrentBuilds или изолированные workspace, post cleanup.
3. Передавай credentials через withCredentials, shell-строки без Groovy interpolation секретов, отключай tracing; не архивируй секреты. Сохраняй digest после публикации оператором, не путай image ID с registry digest.
4. Для shared library применяй vars/src/resources и тесты JenkinsPipelineUnit при наличии. Не добавляй непроверенные плагины.
5. Проверь синтаксис локально насколько возможно; Declarative Linter реального контроллера — только с разрешением. Верни Jenkinsfile, список plugins/credentials IDs, проверки и операторский release handoff.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

---
name: role-devops-terraform-iac
description: "Terraform модули, providers, state и plan. Применяй при соответствующей DevOps задаче."
---

# Terraform модули, providers, state и plan

## Входные данные
Прочитай AGENTS.md, Task Contract, OpenSpec и политику harness/policy/README.md and harness/policy/policy.json. Релевантные источники: terraform/, standards/terraform.md. Если файла нет, сообщи об этом и используй существующую структуру.

## Порядок работы
1. Сверь terraform required_version, providers и lock files; согласуй владельца state, backend, locking, workspace/environment и identity. Не храни credentials в HCL или tfvars.
2. Создай переиспользуемые modules, typed variables, validation, outputs, environment roots. Не передавай секреты через outputs; sensitive не исключает значения из state.
3. Выполни terraform fmt -check -recursive; init -backend=false -lockfile=readonly только при разрешённой загрузке; validate после init. Удалённый plan только с согласованием, не сохраняй сырой plan/state в артефакты.
4. Опиши изменения, imports/moved blocks, риск destroy/replacement, зависимость от Helm/Kubernetes ownership. Apply/destroy/state manipulation только оператору.

## Результат
Верни изменённые файлы, применённые навыки, требования, PASS/FAIL/BLOCKED, проверки с exit code либо NOT_RUN с причиной, риски и операторский handoff. Не выдавай локальную проверку за удалённую.

Frontend-specific: read harness/devops/STACK.md and harness/devops/examples/README.md. The examples are reference-only Python demo artifacts; adapt to the actual Next.js app, package scripts, health endpoints and deployment contract. Existing shared skills and package versions are unchanged. Use assigned paths only. Never bypass guard.py or execute remote operations.

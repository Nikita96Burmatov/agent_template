# Ролевые Skills v5.2

49 исходных навыков сохранены, добавлен 21 (по три на роль). Реестр — `harness/orchestration/role-skills.json`. Навыки доступны Codex через `.agents/skills/`, распределение по ролям регулируется инструкциями, не ACL. Для нового проекта используйте bootstrap и INIT_PROJECT.md. Для существующего v5.1 bootstrap не перезаписывает файлы: сначала сравните и вручную объедините измененные инструкции и конфигурации, затем выполните validator.

# Role skills v5.2

49 original shared skills + 21 role skills. Role assignment is instructional, not a native allowlist or access boundary. All skills remain discoverable in `.agents/skills/`. Only relevant skills should be read. Parent may inspect all roles; children use their own role skills and relevant shared skills. Do not spawn grandchildren.

## orchestrator
- `role-orchestrator-task-routing`
- `role-orchestrator-delegation`
- `role-orchestrator-quality-gates`

## specification
- `role-specification-requirements`
- `role-specification-openspec-planning`
- `role-specification-traceability`

## architect
- `role-architect-technical-design`
- `role-architect-architecture-risk`
- `role-architect-implementation-plan`

## developer
- `role-developer-implementation`
- `role-developer-state-and-ui`
- `role-developer-defect-correction`

## testing
- `role-testing-test-design`
- `role-testing-browser-verification`
- `role-testing-regression-validation`

## reviewer
- `role-reviewer-code-review`
- `role-reviewer-security-review`
- `role-reviewer-acceptance-review`

## devops
- `role-devops-build-validation`
- `role-devops-ci-design`
- `role-devops-environment-readiness`

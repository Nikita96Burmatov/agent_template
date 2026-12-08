# Codex Frontend Harness Starter v6.1 — DevOps & Ansible NGINX TLS

**Универсальный шаблон frontend-проектов, стандартизированный по предоставленному `package.json`**: Next.js 16, React 19, TypeScript 5.9, Tailwind CSS 4, Overmind, Three.js/React Three Fiber, OpenSpec 2.1.1, Playwright, Agent Browser, ESLint, Prettier.

**Источник версий:** пользовательский список зависимостей, не анализ локальных исходников; версии как диапазоны из `package.json`.

## Установка (macOS/Linux)

```bash
bash ~/Desktop/codex-frontend-harness-starter-v6.1/scripts/bootstrap.sh ~/Desktop/my-frontend-app --create
bash ~/Desktop/codex-frontend-harness-starter-v6.1/scripts/bootstrap.sh ~/Desktop/my-frontend-app --create --apply
cd ~/Desktop/my-frontend-app && codex
```

Прочитай `harness/prompts/INIT_PROJECT.md` и используй как промпт инициализации.

## Документация

- `docs/STACK_STANDARDIZATION_RU.md` — **новая** подробная инструкция по стеку.
- `stack/package.dependencies.reference.json` — все точные пользовательские ranges.
- `template/harness/STACK_STANDARD.md` — правила для агента.
- `docs/INSTALL_RU.md` — OpenSpec, внешние Skills и Agent Browser.
- `docs/WORKFLOW_RU.md` — workflow.
- `docs/SKILLS_CATALOG_RU.md` — прежний каталог Skills; плюс три новых стека-специфичных Skills.

Bootstrap **не заменяет** существующие файлы/зависимости и не устанавливает программы. Для обновления v4 существующие инструкции нужно согласованно обновить вручную — скрипт добавит только отсутствующие файлы.


## v5.3: запуск нового проекта
После bootstrap выполни `python3 harness/verify-harness.py` (Python 3.11+). Запусти Codex в корне проекта; доверь конфигурации только после проверки. Отправь: «Создай новое frontend-приложение. Выполни harness/prompts/INIT_PROJECT.md и initialization workflow; используй реальные субагенты. Сначала аудит и план, затем согласование установки и реализации». Bootstrap копирует Harness, а не само приложение. Для установки зависимостей/браузеров нужен разрешённый сетевой доступ. Все 49 общих Skills сохранены; добавлен 21 ролевой Skill. См. docs/MULTI_AGENT_RU.md.



Role skill routing: `harness/orchestration/role-skills.json`. Select relevant skills for the current role, read their SKILL.md and record actual usage. Do not load all skills automatically. See `harness/orchestration/ROLE_SKILLS.md`.

## v5.3
Local evidence journal, command checks, retry metrics, requirement tracking and regression tests. See `docs/OBSERVABILITY_RU.md` and `template/harness/observability/README.md`.


## v5.4
После установки запусти `python3 harness/verify-harness.py`, `python3 harness/observability/test_observe.py`, `python3 harness/policy/test_guard.py`. См. `harness/policy/README.md` и документацию POLICY_RU.md. Bootstrap не обновляет существующие файлы: для миграции сравни изменения и объедини вручную.

## v5.5
Контекстные пакеты, локальная память с проверкой свежести, checkpoints и resume review. См. `docs/CONTEXT_MEMORY_RU.md` и `harness/context/README.md`. Дополнительная проверка: `python3 harness/context/test_context.py`.

## v6.0
Optional programmatic serial DAG execution for an existing application; use interactive Codex for initial dependency installation and project setup. See `docs/PROGRAMMATIC_HARNESS_RU.md` and `template/harness/engine/README.md`. Run `python3 harness/engine/test_engine.py`.

## DevOps extension
For infrastructure tasks read `harness/devops/STACK.md` and `harness/devops/ROUTING.md` and delegate to the `devops` role using the updated registry. Examples under `harness/devops/examples/` are reference-only. Keep frontend dependencies unchanged.


## v6.1 — DevOps & Ansible NGINX TLS
49 global + 30 role skills = 79; six subagents unchanged. Full v6.0 DevOps extension plus Ansible-managed dedicated NGINX edge, TLS delivery, rotation, examples and operator runbook. See `docs/DEVOPS_V6_1_RU.md`. No remote rollout is performed by bootstrap.

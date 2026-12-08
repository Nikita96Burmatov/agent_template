# Multi-agent orchestration v5.2
Главный Codex thread — оркестратор. Шесть TOML ролей: specification, architect, developer, testing, reviewer, devops. Все используют исходные 49 общих навыков; добавлен 21 ролевой Skill. Максимум четыре открытых дочерних потока, reasoning high для главного, архитектора, спецификации и reviewer; medium для остальных. Не фиксируем модель. Sandbox/approval/network settings v5 сохранены. Scope, retry и порядок этапов регулируются инструкциями, а не ACL или движком.

## Создание проекта
1. `bash scripts/bootstrap.sh ~/Desktop/my-frontend-app --create` (dry run).
2. `bash scripts/bootstrap.sh ~/Desktop/my-frontend-app --create --apply`.
3. `cd ~/Desktop/my-frontend-app`; `python3 harness/verify-harness.py`; `codex`.
4. Прочитай/передай `harness/prompts/INIT_PROJECT.md`. Для пустого каталога агент составляет план создания приложения на точном стеке; после согласования выполняет создание и установки. Для существующего — аудит и адаптация. Не перезаписывать пользовательские файлы.
5. Проверь реальное делегирование, OpenSpec и фактические проверки приложения. Статический валидатор не заменяет их.

## Обновление существующего v5
Bootstrap не перезаписывает файлы. Сравни старые AGENTS.md, config.toml и prompts с template, вручную объедини новые секции и сохрани локальные изменения. Не дублируй TOML таблицу [agents]. Запусти валидатор. Существующие изменённые Skills могут вызвать предупреждение о несовпадении хешей; согласуй обновление, не перезаписывай их автоматически.

## Документация Codex
https://developers.openai.com/codex/subagents
https://developers.openai.com/codex/config-reference


Role skill routing: `harness/orchestration/role-skills.json`. Select relevant skills for the current role, read their SKILL.md and record actual usage. Do not load all skills automatically. See `harness/orchestration/ROLE_SKILLS.md`.

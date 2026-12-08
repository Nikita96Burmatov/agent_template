# Рабочий цикл после инициализации

1. Открой репозиторий и сформулируй feature request с наблюдаемыми acceptance criteria.
2. Codex читает AGENTS.md, реальные исходники и OpenSpec; сначала propose/plan.
3. Согласуй спецификацию и план.
4. Codex реализует изменения, используя профильные Skills (локальные и глобальные).
5. Запускаются реальные команды проекта: lint/typecheck/tests/build.
6. При наличии agent-browser запускается локальное приложение, проверяются взаимодействия, overflow и responsive viewports.
7. Независимое review/diff; итоговый отчёт с пройденными и пропущенными проверками.
8. После выполнения acceptance criteria синхронизируй/архивируй изменение в OpenSpec командой, поддерживаемой установленной версией.

## Добавление следующего проекта
Повтори bootstrap с новой директорией, затем используй `harness/prompts/INIT_PROJECT.md`. Глобальные Skills можно переиспользовать: не нужно копировать их в каждый проект. Проектные AGENTS.md и специфические Skills должны отражать правила именно нового репозитория.


## Web-frontend Skills из архива

- Дизайн: `frontend-design`; ревью UI: `web-design-guidelines`.
- React/Next.js: `vercel-react-best-practices`, `vercel-composition-patterns`; анимации: `vercel-react-view-transitions`.
- Проверка в браузере: `agent-browser` + установленный CLI.
- Test-first: `tdd`; исправление ошибок: `diagnosing-bugs`; ревью: `code-review`.
- OpenSpec: `openspec-explore` → `openspec-propose` → `openspec-apply-change` → `openspec-sync-specs` → `openspec-archive-change`.
- Развёртывание через Vercel требует явного разрешения и доступных credentials.
- Полный список: `SKILLS_CATALOG_RU.md`.


## v5.1
Основной агент выбирает workflow из `harness/orchestration/workflows/`, делегирует фактическим субагентам, ждёт зависимые результаты и проверяет gates. Общие Skills из архива доступны всем ролям, без специальных копий. Согласование сохраняется.

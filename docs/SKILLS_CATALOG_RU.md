# Каталог Skills из agents.zip

В пакете **44 импортированных Skills** и 2 Skills исходного шаблона. Все импортированы целиком вместе с `references/`, `scripts/`, `assets/` и другими сопровождающими файлами, если они были в архиве.

Это web-frontend набор: **React Native/Expo** (`vercel-react-native-skills`) не включён. Содержимое передано из пользовательского архива, не обновлено из удалённых репозиториев.

Отдельные Skills могут требовать сторонних CLI, API, аутентификации или issue tracker. Наличие Skill не гарантирует доступности инструмента.

## UI / React / браузер

- `agent-browser`
- `frontend-design`
- `web-design-guidelines`
- `vercel-react-best-practices`
- `vercel-composition-patterns`
- `vercel-react-view-transitions`

## Vercel / frontend deployment

- `deploy-to-vercel`
- `vercel-optimize`
- `vercel-cli-with-tokens`

## OpenSpec

- `openspec-explore`
- `openspec-propose`
- `openspec-apply-change`
- `openspec-update-change`
- `openspec-sync-specs`
- `openspec-archive-change`

## Разработка, тесты и ревью

- `diagnosing-bugs`
- `code-review`
- `tdd`
- `prototype`
- `codebase-design`
- `improve-codebase-architecture`
- `domain-modeling`
- `implement`
- `implement-spec`

## Исследования и планирование

- `research`
- `wayfinder`
- `to-spec`
- `to-tickets`
- `to-questionnaire`
- `triage`
- `grill-me`
- `grill-with-docs`
- `grilling`

## Процессы, метанавыки и документация

- `setup-matt-pocock-skills`
- `writing-for-agents`
- `writing-guidelines`
- `handoff`
- `wait-what`
- `ask-matt`
- `wizard`
- `find-skills`
- `pr`
- `retro`
- `teach`

## Важные правила

- OpenSpec — главный источник спецификаций; `to-spec` и `implement-spec` использовать только если осознанно выбран другой workflow, не смешивать их с OpenSpec.
- `deploy-to-vercel` и `vercel-cli-with-tokens` не означают разрешения на публикацию: нужна явная санкция пользователя.
- Сначала проверь `SKILL.md` и любые запускаемые скрипты. Источник Skills — пользовательский `agents.zip`.
- Некоторые Skills имеют `disable-model-invocation: true`: они предназначены для явного вызова.
- Для простого проекта необязательно активировать все Skills: выбирай релевантный по задаче.


## Новые Skills v5 (стандарт стека)
- `tailwind-v4-ui` — CSS-first Tailwind v4.
- `overmind-state` — управление состоянием Overmind.
- `react-three-fiber-scene` — Three.js и React Three Fiber.

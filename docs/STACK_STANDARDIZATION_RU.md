# Стандартизация Next.js Frontend Harness v5

## Основа

Этот шаблон основан **на точных зависимостях, предоставленных пользователем**, а не на доступе к локальному `fronted-app`. Точный список диапазонов: `stack/package.dependencies.reference.json`. После bootstrap копируется в `harness/STACK_DEPENDENCIES.json`.

## Базовый стек

- Next.js ^16.0.0, React/React DOM ^19.0.0
- TypeScript ^5.9.3, @types/node ^24, @types/react ^19, @types/react-dom ^19
- Tailwind CSS ^4.0.0, @tailwindcss/postcss ^4.0.0, PostCSS ^8.0.0
- Overmind ^28.2.1, overmind-react ^29.2.1
- Three.js ^0.187.0, @react-three/fiber ^9.8.2, @types/three ^0.187.0
- OpenSpec 2.1.1, Playwright ^1.58.0, agent-browser 0.43.0
- ESLint ^10.15.0, eslint-config-next ^16.0.0, Prettier ^3.0.0

Все версии — декларируемые диапазоны из package.json; фактическую совместимость и установленные версии проверяй после установки с lockfile.

## Новые Skills

- `$tailwind-v4-ui`: CSS-first Tailwind 4 и дизайн-токены.
- `$overmind-state`: типобезопасное состояние приложения.
- `$react-three-fiber-scene`: 3D-сцены, client boundary и производительность.

## Настройка нового проекта

1. Распакуй v5 на Desktop.
2. Запусти `scripts/bootstrap.sh /путь/к/frontend --apply` (до применения можно dry-run).
3. Открой `harness/STACK_STANDARD.md` и сопоставь с фактическим `package.json`.
4. Запусти Codex и передай `harness/prompts/INIT_PROJECT.md`.
5. Codex должен предложить изменения зависимостей, не устанавливая их автоматически.
6. При необходимости и после проверки установи OpenSpec / agent-browser по `docs/INSTALL_RU.md`, инициализируй OpenSpec и проверь доступность Skills.
7. Запусти существующие npm scripts, браузерные тесты только при наличии настроенного окружения.

## Безопасность

Bootstrap не перезаписывает существующие файлы и не меняет package.json. `stack/package.dependencies.reference.json` — эталон, НЕ полноценный package.json (без name, scripts и engines).

Если перенастраиваешь существующий v4, bootstrap пропустит уже имеющиеся `AGENTS.md`, конфиги и промпты: новые файлы добавятся, но устаревшие инструкции нужно обновить вручную или с Codex после review diff.

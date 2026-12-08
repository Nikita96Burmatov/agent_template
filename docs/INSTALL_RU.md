# Установка Codex Harness, OpenSpec, Skills и agent-browser

## 0. Предварительные условия
- Git, Codex CLI, Node.js/npm либо поддерживаемый альтернативный пакетный менеджер.
- Проверь версии: `node -v`, `npm -v`, `codex --version`, `git --version`.
- Если нужные инструменты уже установлены, не переустанавливай их автоматически.
- Не запускай установочные скрипты из интернета без проверки происхождения.

## 1. Копирование шаблона в проект

```bash
bash ~/Desktop/codex-frontend-harness-starter-v5.1/scripts/bootstrap.sh ~/Desktop/my-frontend-app
bash ~/Desktop/codex-frontend-harness-starter-v5.1/scripts/bootstrap.sh ~/Desktop/my-frontend-app --apply
```

Первый вызов — dry run. Второй копирует только отсутствующие файлы. Создание нового проекта — отдельный шаг: этот скрипт не генерирует приложение.

## 1.1. Skills уже включены в шаблон

Внутри находится полный web-frontend набор из пользовательского `agents.zip`, включая OpenSpec Skills, Matt Pocock engineering Skills, Vercel React Skills, Agent Browser Skill и вспомогательные файлы. **Для этих Skills повторно выполнять `npx skills add` не требуется.** Внешние установки через `npx skills` нужны только для обновления или добавления нового Skill после проверки источника. См. `SKILLS_CATALOG_RU.md`.

Для добавления Skills в старый проект без других файлов:

```bash
bash ~/Desktop/codex-frontend-harness-starter-v5.1/scripts/bootstrap.sh ~/Desktop/fronted-app --skills-only --apply
```

## 2. OpenSpec
Официальный репозиторий: https://github.com/Fission-AI/OpenSpec

Установка через npm (проверь требование к Node в актуальном README):

```bash
npm install -g @fission-ai/openspec@latest
openspec --version
cd ~/Desktop/my-frontend-app
openspec init
```

При инициализации выбери **Codex**. В твоей версии может работать `openspec init --tools codex`, но сначала сверяй `openspec init --help`. После init посмотри выданное имя команды для Codex, обычно вида `$openspec-propose` (синтаксис зависит от релиза). Не копируй вручную шаблонную структуру `openspec/`: её создаёт CLI.

## 3. Менеджер Skills Vercel (необязательное обновление/добавление)
Репозиторий: https://github.com/vercel-labs/skills

```bash
npx skills --help
npx skills add anthropics/skills --list
npx skills add mattpocock/skills --list
npx skills add vercel-labs/agent-browser --list
```

**Выбирай только нужные навыки после чтения их SKILL.md и проверки зависимостей.** Для глобальной установки в Codex (интерактивный выбор):

```bash
npx skills add anthropics/skills -g -a codex
npx skills add mattpocock/skills -g -a codex
npx skills add vercel-labs/agent-browser -g -a codex
```

Без `-g` — проектная установка. Точные поддерживаемые опции проверяй по `npx skills --help`. Проверяй дубли имен и конфликт между внешними specification Skills и OpenSpec. Не устанавливай все Skills без разбора.

## 4. Agent Browser
Репозиторий: https://github.com/vercel-labs/agent-browser

```bash
npm install -g agent-browser
agent-browser install
agent-browser --version
agent-browser skills get core
```

Тест локального сайта после запуска dev server:

```bash
agent-browser open http://localhost:3000
agent-browser snapshot -i
agent-browser close
```

`localhost:3000` — пример: настоящий порт смотри в проекте. Браузерную проверку применяй только в тестовой/локальной среде. Не открывай с агентом приватные production-сессии.

## 5. Codex и ограничения
- Конфигурация: `.codex/config.toml`, правила: `AGENTS.md`.
- Skills проекта: `.agents/skills/`; глобальные: `~/.agents/skills/`.
- OpenSpec и agent-browser **не являются MCP-серверами автоматически**.
- При необходимости сети для установки — отдельное осознанное разрешение. Не включай `danger-full-access` в стандартном шаблоне.
- У `.codex/config.toml` есть правила доверия проекту; проверь, что Codex загрузил настройки.

## 6. Начальная задача Codex
Открой проект через `codex` и передай файл `harness/prompts/INIT_PROJECT.md` как текст запроса. Сначала — аудит и план, затем отдельное согласование установки/правок.

## 7. Поддержка и обновления
Проверяй изменения и версии до обновления сторонних Skills. Фиксируй важные источники/версии/хеши в проектной документации, если нужна воспроизводимость. Не коммить токены и секреты.


## v5.1
Для пустого проекта используй `--create --apply`. Для проверки файлов: `python3 harness/verify-harness.py` (Python 3.11+). Предпочитай локальные версии CLI из STACK_DEPENDENCIES.json, не устанавливай latest поверх стандарта; старые примеры глобальной установки выше — только альтернативы после согласования. Запусти Codex заново после изменения конфигурации, проверь доверие проекту и реальное делегирование.


## v5.4
После установки запусти `python3 harness/verify-harness.py`, `python3 harness/observability/test_observe.py`, `python3 harness/policy/test_guard.py`. См. `harness/policy/README.md` и документацию POLICY_RU.md. Bootstrap не обновляет существующие файлы: для миграции сравни изменения и объедини вручную.

## v5.5
После bootstrap дополнительно запустите `python3 harness/context/test_context.py`. См. `CONTEXT_MEMORY_RU.md`; исключите `.harness-runs/` и `.harness-memory/` из Git.

# Требования платформ / Platform requirements

Проверено 1 декабря 2026 г.

- **Agent Skills.** Каталог совпадает по имени с `name`, а `SKILL.md` начинается с YAML front matter. Обязательны `name` и `description`. Для имени действуют ограничение в 64 символа, нижний регистр, цифры и одиночные дефисы между частями. Описание занимает до 1024 символов. Ссылки на ресурсы относительные. Метаданные используются для выбора, инструкции читаются при активации, справочники и скрипты востребованы по ходу задачи. [Спецификация](https://agentskills.io/specification).
- **Codex.** Документированы `.agents/skills/` проекта и `~/.agents/skills/` пользователя. В CLI и расширении навыки можно выбирать через `/skills` или упоминать через `$`. Неявный выбор зависит от описания. Обнаружение HumanWrite проверено через `skills/list` локального Codex App Server 0.172.0. Эта проверка подтверждает загрузку метаданных. [Build skills](https://learn.chatgpt.com/docs/build-skills), [App Server](https://learn.chatgpt.com/docs/app-server).
- **Claude Code.** Документированы `.claude/skills/` и `~/.claude/skills/`, вызов по имени через `/humanwrite` после установки, а также активация по описанию. Доступ к инструментам определяется настройками и разрешениями хоста. [Claude Code Skills](https://code.claude.com/docs/en/skills).
- **Cursor.** Официальная страница перечисляет проектные `.cursor/skills/` и `.agents/skills/` и соответствующие пользовательские каталоги. Обнаружение происходит при запуске, затем агент может выбрать навык по задаче. Для ручного вызова используйте меню навыков, если оно доступно на вашей поверхности. [Cursor Agent Skills](https://cursor.com/docs/skills).

Для будущих изолированных прогонов Codex документирует `codex exec`. При подготовке пилота надо проверить настройку модели, авторизацию, лимиты и степень изоляции на конкретном хосте. [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode).

English summary. HumanWrite uses only the portable metadata and supporting-file conventions. Codex project discovery passed on the local macOS CLI. Claude Code and Cursor paths are documented and remain pending hands-on verification.

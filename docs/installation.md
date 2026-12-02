# Installation / Установка

Copy the whole `skills/humanwrite/` directory, including its references and license, into the applicable parent directory. Use a fresh project or a destination where `humanwrite` does not already exist. For a GitHub checkout, clone the chosen revision first and use the same local copy procedure.

Скопируйте каталог `skills/humanwrite/` целиком, включая справочники и лицензию, в подходящий каталог агента. Используйте новый проект или место, где ещё нет `humanwrite`. При установке из GitHub сначала получите нужную ревизию, затем выполните те же шаги.

| Host | Project directory | User directory | Verification |
|---|---|---|---|
| Codex | `.agents/skills/` | `~/.agents/skills/` | Discovery verified on macOS for project scope |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | Official documentation reviewed |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` | Official documentation reviewed |

From the target project, in a shell on macOS or Linux:

```sh
mkdir -p .agents/skills
cp -R /path/to/humanwrite/skills/humanwrite .agents/skills/
```

The example targets Codex. For user scope, substitute `"$HOME/.agents/skills"` as the destination when you want the skill in all your projects. Linux and Windows installations have not been exercised in this workspace.

Пример предназначен для Codex. Для установки на уровне пользователя подставьте `"$HOME/.agents/skills"`, если хотите использовать навык во всех проектах. Установка в Linux и Windows практически не проверялась.

In a new Codex CLI session, run `/skills` or type `$` and pick `humanwrite`. In Claude Code the documented command for a skill with this name is `/humanwrite`. On Cursor, select the skill where your surface offers a skills menu, or request a matching editorial task. Automatic selection depends on metadata and host settings.

В новом сеансе Codex CLI введите `/skills` или `$` и выберите `humanwrite`. Для Claude Code документация задаёт вызов `/humanwrite`. В Cursor используйте меню умений, если оно доступно, или сформулируйте редакционную задачу обычными словами. Автовыбор зависит от описания и настроек хоста.

For updates, back up any local edits and replace the installed folder with the new complete copy. To uninstall, remove only that installed folder. Restart the host if the list has not refreshed. Existing host instructions can optionally absorb selected paragraphs from [the global writing rules](../optional/GLOBAL_RULES.md) by manual merge.

Для обновления сохраните свои правки и замените каталог новой полной копией. Для удаления уберите только установленный каталог навыка. Перезапустите хост, если список не обновился. Для повседневных ответов можно вручную добавить нужные абзацы из [глобальных правил](../optional/GLOBAL_RULES.md) к существующим инструкциям своего агента.

Sources and version checks / Источники и проверка версий. [Platform requirements](research/standards.md).

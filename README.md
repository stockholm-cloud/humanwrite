# HumanWrite

[Русская версия](README.ru.md)

HumanWrite is a standalone Agent Skill for editing Russian, English, and mixed-language prose, reviewing revisions, and drafting from supplied facts. It aims to improve clarity and naturalness while preserving claims, technical details, and authorial voice.

Copy [`skills/humanwrite`](skills/humanwrite/) into your host’s skills directory. Codex project discovery passed in a temporary project on macOS. See [installation](docs/installation.md) for user-scoped paths, updates, and the status of Claude Code and Cursor.

In Codex CLI, select `$humanwrite`, then ask for the work in ordinary language.

- “Light edit this UK English support email and keep the delivery date.”
- «Убери канцелярит из инструкции, сохрани команду и пути без изменений».
- “Compare these two versions and flag any change in certainty or scope.”

| Mode | Use |
|---|---|
| `auto` | Select the least intensive workflow for the task |
| `light` | Make local corrections |
| `balanced` | Improve clarity in context, the default |
| `deep` | Revise substantially and compare important claims |
| `analyze` | Diagnose with examples and suggestions |
| `verify` | Compare an original and its revision |

The skill uses your host’s existing model and its normal usage allowance. It provides text instructions and needs no additional API key, Python runtime, or separately hosted service. Processing location and data handling depend on your host and provider. Selected references add context to the request. Token overhead and writing quality remain unmeasured.

[Optional everyday writing rules](optional/GLOBAL_RULES.md) can be merged into existing host instructions at your discretion. The installed skill activates per task.

For contributions, read the [development guide](docs/development.md), run the structural tests, and record results. See [limitations](docs/limitations.md), [project status](docs/STATUS.md), and [research and attribution](THIRD_PARTY_NOTICES.md). License: [MIT](LICENSE).

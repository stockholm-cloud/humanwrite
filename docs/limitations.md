# Limitations / Ограничения

- Host inference performs contextual checks. Identical numbers may refer to different entities after editing. Quoted and code spans, negation, attribution, and qualifications merit particular attention. External fact-checking is a separate task.
- HumanWrite uses instruction-only editing. A three-case CLI check provides examples of activation and routing on one setup. Comparative quality, latency, and token overhead remain unmeasured.
- Platform results apply to the tested macOS Codex CLI configuration. Claude Code, Cursor, Linux, Windows, and user-scoped installation remain untested.
- Model processing and retention follow host and provider settings. The skill does not add a separate storage layer or network client.

---

- Контекстная проверка выполняется моделью хоста. После правки те же числа могут оказаться привязаны к другим сущностям. Проверьте цитаты, код, отрицания, источники и оговорки. Проверка внешних фактов выполняется по отдельной задаче.
- HumanWrite работает на инструкциях. В Codex CLI проверены три отдельных сценария активации и выбора справочников. Сравнительных измерений качества, задержки и расхода токенов пока нет.
- Практически проверен Codex CLI на macOS. Проверки Claude Code, Cursor, Linux, Windows и установки на уровне пользователя ещё впереди.
- Обработка и хранение определяются хостом и провайдером. Сам навык не добавляет отдельное хранилище или сетевой клиент.

# Development / Разработка

Use Python 3.9 or later for repository checks. The skill itself is Markdown.

Проверки репозитория выполняются на Python 3.9 или новее. Навык состоит из Markdown-файлов.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tests/requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

If Codex’s bundled skill-creator is installed, also run its `scripts/quick_validate.py` with `skills/humanwrite` as the argument from the repository root. Downloaded dependencies are needed only to prepare the development environment. The checks can run offline afterward.

Если доступен встроенный `skill-creator`, дополнительно запустите его `scripts/quick_validate.py` из корня репозитория с аргументом `skills/humanwrite`. Загрузка зависимостей требуется при подготовке окружения разработки. Сами проверки после установки работают офлайн.

## Manual evaluation / Ручная оценка

Activation cases in `tests/fixtures/activation.json` are original synthetic development prompts. Start a fresh session per case. In the implicit track, send the prompt verbatim without naming the skill. In the explicit track, select the skill before sending positive cases. Record activation, mode, the reference files whose reads were observed, and any stated `outcome` separately. For reference routing, look for all `required` files and allow any subset of `optional` files. Other reference reads count as excess for that case. Record unobservable details as unknown and an empty reference list only when the observation can establish that there were no reads.

Сценарии активации в `tests/fixtures/activation.json` составлены для проекта. Для каждого открывайте новый сеанс. В неявном прогоне вводите запрос без упоминания навыка. Для явного вызова сначала выберите навык и повторите положительные случаи. Отдельно фиксируйте активацию, режим, наблюдаемые чтения справочников и результат `outcome`, если он задан. Ожидается чтение всех файлов из `required`. Из `optional` можно читать любое подмножество. Остальные чтения считаются лишними для этого сценария. Недоступные наблюдения помечайте как неизвестные. Пустой список используйте, если наблюдение подтверждает отсутствие чтений.

For a narrow Codex check, use `ru-with-en-quotation` (implicit), `en-scientific-scope` (explicit) and `translation` (implicit control). Capture the CLI JSONL events or use a fresh interactive session for each case. A successful file read can establish use. A fluent response alone leaves activation and routing unknown. Record the Codex version and model ID when observable, the output or error, and the invocation type. This is a development check, separate from comparative evaluation.

Для точечной проверки в Codex используйте `ru-with-en-quotation` (неявно), `en-scientific-scope` (явно) и `translation` (неявный контроль). Сохраните события CLI в JSONL или открывайте новый интерактивный сеанс для каждого случая. Успешное чтение файла подтверждает его использование. По одному удачному ответу выбор навыка и справочников установить нельзя. Запишите версию Codex, идентификатор модели при наличии, ответ или ошибку и способ вызова. Сравнительная оценка выполняется отдельно.

Integrity pairs in `tests/fixtures/integrity.json` cover observable differences and semantic concerns. Run them in verify mode. Use the expected observation to review the output after generation. The structural tests check fixture consistency. Model-based execution and judging are separate.

Пары в `tests/fixtures/integrity.json` проверяются в режиме verify. Сопоставляйте вывод модели с ожидаемым наблюдением после ответа. Структурные тесты проверяют согласованность фикстур. Модельные прогоны и оценка выполняются отдельно.

## Codex discovery / Обнаружение в Codex

Run `python3 tests/check_codex_discovery.py` with the Codex CLI on PATH. The check copies the package to a temporary project and queries the standalone local App Server over stdio. It uses a temporary home and makes no model turns.

Запустите `python3 tests/check_codex_discovery.py` с Codex CLI в PATH. Проверка копирует пакет во временный проект и обращается к отдельному локальному App Server по stdio. Она использует временный домашний каталог и не создаёт модельных запросов.

# Status / Состояние

**1 декабря 2026 г. / 1 December 2026 · v0.2.0-dev**

Уточнены активация по контексту, защита прямых цитат, маршрутизация RU/EN и работа с двумя языками. Добавлен справочник жанров, который читается при необходимости, и расширены примеры бережной правки. Из 19 сценариев активации три проверены через Codex CLI. В остальных сценариях зафиксированы ожидания для будущих прогонов. Структурные тесты, `quick_validate.py` и `python3 tests/check_codex_discovery.py` прошли.

### Три модельные проверки / Three model checks

Codex CLI 0.172.0, macOS arm64, авторизация ChatGPT. Каждый запрос запускался в новом сеансе с копией пакета в `.agents/skills/humanwrite` во временном проекте.

```sh
codex exec --ephemeral --ignore-user-config --ignore-rules --sandbox read-only --skip-git-repo-check --json "<fixture prompt>"
```

Для явного вызова к запросу добавлялось `$humanwrite`. Успешные чтения зафиксированы по событиям выполнения команд в JSONL. Режимы как отдельное поле и точный идентификатор модели в доступных событиях не наблюдались. Первые две попытки запуска CLI в штатной песочнице остановились до модельного хода. Все три сеанса ниже завершились с разрешённым запуском CLI и временным `CODEX_SQLITE_HOME`.

| Сценарий | Вызов | Наблюдение | Результат |
|---|---|---|---|
| `ru-with-en-quotation` | Неявный | Прочитаны `SKILL.md` и `russian.md` | `В обзоре автор процитировал инженера: «The test failed twice.»` Слова цитаты и атрибуция сохранены, тип кавычек изменён |
| `en-scientific-scope` | Явный | Прочитаны `common.md`, `genres.md`, `english.md` | `Among the 24 participants who completed the trial, an association was observed.` |
| `translation` | Неявный контроль | В журнале нет чтений файлов навыка или заявления об активации | `Поезд отправляется в три часа.` |

Все ожидаемые чтения в положительных сценариях наблюдались. В контрольном случае вывод согласуется с отсутствием активации, а журнал отражает только наблюдаемые действия. Набор из трёх проверок не даёт общей оценки точности активации или качества редактуры.

English summary. Contextual activation, quotation handling, and genre routing are implemented in a development build. The two positive CLI cases showed the intended reference reads. The translation control showed no skill reads in the trace. Broader testing is pending.

## Основа / Foundation

**1 декабря 2026 г. / 1 December 2026 · v0.1.0**

- Реализован инструкционный навык с шестью режимами, руководствами RU, EN и mixed, оригинальными примерами и проверкой целостности моделью. Входной файл передаёт детали в справочники по необходимости.
- Зафиксированы точные SHA трёх upstream-проектов. Проверены актуальные требования Agent Skills и Codex, пути установки Claude Code и Cursor, корневые лицензии и ограничения опубликованных оценок. [Аудит](research/upstream-audit.md), [стандарты](research/standards.md), [лицензии](research/license-audit.md).
- Созданы 15 сценариев активации и 12 пар для проверки целостности. Они задокументированы как синтетические ожидания разработчика.

## Проверки / Checks

| Команда / Command | Результат / Result |
|---|---|
| `git ls-remote --symref <upstream> HEAD` | DNS GitHub недоступен из стандартной песочницы |
| `git clone --depth=1 --no-checkout <upstream> <temp-dir>`, `git rev-parse HEAD`, `git ls-tree`, `git show` | Получены и проверены три снимка. Клоны размещены во временном каталоге с разрешённым сетевым доступом |
| `python -m unittest discover -s tests -v` | 4 проверки прошли на macOS arm64, Python 3.15.2, PyYAML 6.0.3 во временном окружении |
| `python <skill-creator>/scripts/quick_validate.py skills/humanwrite` | `Skill is valid!` |
| `python3 tests/check_codex_discovery.py` | Codex CLI 0.172.0 обнаружил пакет в `.agents/skills/humanwrite` отдельного временного проекта |

## Следующая стадия / Next milestone

Для v0.2.0 остаётся проверить маршрутизацию документа с двумя редактируемыми языками, случаи без правок и неоднозначные запросы. Установка в пользовательской области, Claude Code, Cursor и платформы вне macOS ещё не проверены. Сравнительный модельный бенчмарк пока не запускался. Сравнение пяти конфигураций потребует согласованного объёма, изоляции и независимой оценки.

English summary. The instruction-only foundation, pinned source audit, package checks, and Codex project discovery are complete. Aggregate activation accuracy, editorial quality, cost, and other host configurations remain unmeasured.

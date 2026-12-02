# Architecture / Архитектура

The only installable directory is `skills/humanwrite/`. The host reads discovery metadata, loads `SKILL.md` when selected, and opens references for the applicable language and depth. The host model performs the edit and checks claims. The edit path includes a bounded repair when facts or protected content drift. Research, evaluation fixtures, development tests, and optional global guidance live outside the installable directory.

Устанавливаемый каталог — `skills/humanwrite/`. Хост использует метаданные для обнаружения, загружает `SKILL.md` при выборе и открывает справочники по языку и глубине задачи. Модель выполняет редактуру и сверяет утверждения. При нарушении целостности предусмотрена одна попытка точечной правки. Исследования, оценочные примеры, тесты разработки и добровольные глобальные правила находятся за пределами устанавливаемого каталога.

[Design decision / Проектное решение](decisions/0001-instruction-only.md).

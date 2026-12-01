# Как внести вклад / Contributing (Java)

Любая помощь приветствуется: исправление опечаток, уточнение объяснений, проверка кода на новых версиях JDK, улучшение переводов и добавление новых заданий.

Any help is welcome: fixing typos, clarifying explanations, testing code on newer JDK versions, improving translations, and adding new tasks.

## Куда вносить изменения / Where to Edit

- **RU:** `src/ru/part1/stage_*.md` (Этапы 0–12) и `src/ru/part2/adv_*.md` (Этапы 13–32), приложения в `stage_apps.md` и `adv_apps.md`.
- **EN:** `src/en/part1/stage_*.md` (Stages 0–12) and `src/en/part2/adv_*.md` (Stages 13–32), appendices in `stage_apps.md` and `adv_apps.md`.

## Правила оформления / Guidelines

1. Любой полный пример в блоке `java` должен компилироваться на **Java 17+** без ошибок.
   *(Every full `java` code block must compile on **Java 17+** without errors.)*
2. Не меняйте номера существующих заданий (`001`–`100`) — новые добавляйте в конец (например, `101`, `102`, `103` и т. д.) или через отдельный Issue.
   *(Do not renumber existing tasks (`001`–`100`)—append new ones at the end, e.g., `101`, `102`, `103`, etc., or open an Issue first.)*
3. При добавлении нового задания обязательно добавьте ссылку на подсказку и саму подсказку в Приложении А (`Appendix A`).
   *(When adding a new task, include both the hint link in the task card and the hint itself in Appendix A.)*

## Локальная проверка перед PR / Local Check

```bash
javac projects/cli-budget-tracker/src/*.java && java -cp projects/cli-budget-tracker/src Main
```

## Что сделано
-

## Зачем
Closes #

## Как проверить
1. `pip install -r requirements.txt`
2. `pytest -q`
3. `python -c "from calculator import divide; divide(1, 0)"` → `ZeroDivisionError`

## Чек-лист автора
- [ ] Ветка актуальна относительно `main`
- [ ] Коммиты атомарные, сообщения по Conventional Commits
- [ ] Тесты добавлены/обновлены
- [ ] Локально пройдены `ruff check .` и `pytest -q`
- [ ] Секретов и отладочной печати нет
- [ ] Документация обновлена, если менялось поведение

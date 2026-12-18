# Правила контрибьюта

## 1. Ветки

- `main` — защищённая ветка, прямой push запрещён.
- Именование: `type/short-kebab-description`, например `feature/calculator`, `fix/divide-zero`, `docs/readme-ru`.
- Ветка живёт не более 1–2 дней.

## 2. Коммиты

Один коммит — одно логическое атомарное изменение. Формат (Conventional Commits):

```text
feat(calc): добавить деление с проверкой на ноль

Метод divide бросает ZeroDivisionError при b == 0.
Добавлены тесты на граничные случаи.
```

Допустимые типы: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`, `perf`, `build`.

## 3. Pull Request

1. Полностью заполнить шаблон PR (`.github/pull_request_template.md`).
2. Дождаться зелёного CI (`ruff`, `pytest`, `commitlint`).
3. Получить минимум 1 approve ревьюера.
4. Выполнить Squash merge в `main`.

## 4. Культура ревью

- Комментарии привязаны к конкретной строке и содержат предложение.
- Используются префиксы: `must fix` (блокирующее), `nit` (неблокирующее), `question` (уточнение).
- Автор отвечает на каждый комментарий.

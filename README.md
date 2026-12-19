# Учебный проект по Git-flow (русская версия, чистая история)

Демонстрационный репозиторий для лабораторной работы №7: Git-flow и культура code review.

## Требования

- Python 3.10+
- Git 2.40+
- Node.js 20+ (опционально, для commitlint)

## Установка (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pre-commit install
pre-commit install --hook-type commit-msg
```

## Запуск тестов и линтера

```powershell
ruff check .
pytest -q
```

## Ветвление

Модель GitHub Flow: `main` защищена, вся работа — через короткоживущие ветки `feature/*`, `fix/*`, `docs/*`. Слияние — через Pull Request (squash merge), история линейная.

## Коммиты

Используется стандарт Conventional Commits:

```text
<type>(<scope>): <subject>
```


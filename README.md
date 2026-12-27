# Aircraft Tracker

Курсовая работа: интеграция с внешними API для получения информации о самолётах в воздушном пространстве выбранной страны.

## Описание

Программа запрашивает у пользователя название страны, получает её географические координаты через **nominatim.openstreetmap.org**, а затем запрашивает у **opensky-network.org** информацию о самолётах, находящихся в воздушном пространстве этой страны.

Данные о самолётах сохраняются в JSON-файл (`data/aeroplanes.json`). Пользователь может:
- Получить топ N самолётов по высоте полёта (сортировка по убыванию).
- Отфильтровать самолёты по стране регистрации.
- Отфильтровать самолёты по диапазону высот.

## Структура проекта

```text
Project_2_Aircraft_tracker/
├── data/
│   └── aeroplanes.json      # Сохранённые самолёты
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── base_api.py      # Абстрактный класс BaseAPI
│   │   └── aeroplanes_api.py # Реализация AeroplanesAPI
│   ├── models/
│   │   ├── __init__.py
│   │   └── aeroplane.py     # Модель Aeroplane
│   ├── storage/
│   │   ├── __init__.py
│   │   ├── base_saver.py    # Абстрактный класс BaseSaver
│   │   └── json_saver.py    # Реализация JSONSaver
│   └── main.py              # CLI и user_interaction
├── tests/
│   ├── __init__.py
│   ├── test_api.py
│   ├── test_aeroplane.py
│   ├── test_json_saver.py
│   └── test_main.py
├── .gitignore
├── pyproject.toml
├── README.md
└── poetry.lock
```
##  Установка и запуск
### Требования
- Python 3.14+
- Poetry

### Установка зависимостей
```bash
poetry install
```
### Запуск программы
```bash
poetry run python -m src.main
```
или
```bash
poetry shell
python -m src.main
```
### Тестирование
```bash
pytest --cov=src --cov-report=term-missing tests/
```
### Для генерации HTML-отчёта:
```bash
pytest --cov=src --cov-report=html tests/
```
Отчёт будет в папке htmlcov/index.html.

## Архитектура
 - BaseAPI — абстрактный класс для работы с API (методы connect, get_coordinates, get_aeroplanes).

 - AeroplanesAPI — реализация для nominatim + opensky.

 - Aeroplane — модель самолёта с инкапсуляцией, валидацией и сравнением по скорости/высоте.

 - BaseSaver — абстрактный класс для хранилища (методы add_aeroplane, get_aeroplanes, delete_aeroplane).

 - JSONSaver — реализация для JSON-файла.

 - user_interaction — CLI для взаимодействия с пользователем.
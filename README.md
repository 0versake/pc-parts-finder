# pc-parts-finder

[![Tests](https://github.com/0versake/pc-parts-finder/actions/workflows/tests.yml/badge.svg)](https://github.com/0versake/pc-parts-finder/actions/workflows/tests.yml)

Локальная программа для поиска выгодных комплектующих ПК на площадках объявлений и в магазинах Казахстана.

Сейчас программа собирает объявления с Kaspi Объявлений (Астана, категория «Электроника») по поисковому запросу, достаёт название, цену, город и ссылку и сохраняет их в локальную базу SQLite.

**Статус:** в разработке.

## Возможности

- [x] Загрузка страницы поиска Kaspi Объявлений
- [x] Разбор объявлений: название, цена, город, ссылка
- [x] Сохранение в локальную базу без дубликатов
- [ ] Поиск объявлений дешевле средней цены
- [ ] OLX и проверенные магазины
- [ ] Подбор сборки под бюджет

## Стек

Python, httpx, BeautifulSoup, SQLite

## Как запустить

1. Установить Python 3.10 или новее
2. Склонировать репозиторий и перейти в папку проекта
3. Создать окружение: `python -m venv .venv`
4. Включить его: `.venv\Scripts\Activate.ps1` (Windows) или `source .venv/bin/activate` (macOS/Linux)
5. Установить библиотеки: `pip install -r requirements.txt`
6. Запустить: `python main.py`

## Тесты

```
pip install -r requirements-dev.txt
pytest
```

## Лицензия

MIT

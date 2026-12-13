## Вариант 6

# Products CLI

CLI-приложение для обработки списка товаров.

## Возможности

- Применение скидок.
- Фильтрация по категориям.
- Расчёт налога.
- Последовательная обработка товаров.
- Сохранение результата в JSON.
- Журналирование событий.


## Запуск

```bash
python main.py -i data/input.json -o data/result.json -m checkout

## Тесты 
python3 -m unittest discover -s tests -v

## Режимы работы

Приложение поддерживает три режима:

- `checkout` — обработка товаров с расчётом итоговой стоимости.
- `discount` — применение скидки к товарам.
- `filter` — фильтрация товаров по категории.

## Обработка ошибок

## Команды для вывода
python3 main.py -i data/no_file.json -o data/test.json -m checkout
echo $?

python3 main.py -i data/input.json -o / -m checkout
echo $?

echo "{invalid json}" > data/broken.json
python3 main.py -i data/broken.json -o data/test.json -m checkout
echo $?

python3 main.py -i data/input.json -o data/test.json -m checkout
echo $?


Программа использует следующие коды завершения:

- `0` — успешное выполнение.
- `1` — Нет входного файла.
- `2` — Ошибка сохранения.
- `3` — Некорректный JSON.

## Структура проекта

- `src/productscli/` — основные модули приложения.
- `tests/` — автоматические тесты.
- `data/` — входные данные и журнал приложения.
- `main.py` — точка входа CLI.
- `pyproject.toml` — настройки проекта.

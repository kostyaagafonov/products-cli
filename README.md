# Products CLI

## Вариант 6 — Closure_6: Shopping Cart

CLI-приложение для обработки списка товаров в формате JSON.

## Возможности

- Применение скидок к товарам.
- Фильтрация товаров по категориям.
- Расчёт налога.
- Последовательное выполнение операций.
- Сохранение результатов в JSON.
- Журналирование событий.
- Обработка ошибок при чтении и сохранении файлов.

## Структура проекта

- `src/productscli/` — основные модули приложения.
- `src/productscli/factories/` — фабрики функций для обработки товаров.
- `tests/` — автоматические тесты.
- `data/` — входные данные и журнал приложения.
- `main.py` — точка входа CLI.
- `pyproject.toml` — настройки проекта.

## Запуск приложения

```bash
python3 main.py -i data/input.json -o data/result.json -m checkout
```

## Режимы работы

Приложение поддерживает три режима:

- `checkout` — обработка товаров с расчётом итоговой стоимости.
- `discount` — применение скидки.
- `filter` — фильтрация товаров по категории.

## Запуск тестов

```bash
python3 -m unittest discover -s tests -v
```

## Обработка ошибок

Программа предусматривает обработку следующих ошибок:

| Код завершения | Описание |
|---|---|
| `0` | Успешное выполнение |
| `1` | Отсутствует входной файл |
| `2` | Ошибка сохранения результата |
| `3` | Некорректный JSON |

## Примеры проверки ошибок

```bash
python3 main.py -i data/no_file.json -o data/test.json -m checkout
echo $?

python3 main.py -i data/input.json -o / -m checkout
echo $?

echo "{invalid json}" > data/broken.json
python3 main.py -i data/broken.json -o data/test.json -m checkout
echo $?

python3 main.py -i data/input.json -o data/test.json -m checkout
echo $?
```

## Профилирование

Для анализа производительности использовались инструменты `cProfile` и `timeit`.

- `cProfile` — анализ количества вызовов функций и времени выполнения.
- `timeit` — измерение времени выполнения функции применения скидки.

## Журналирование

События работы приложения записываются в файл `data/app.log`.


Logging

Для записи событий используется модуль logging.

DEBUG — подробная отладочная информация.

INFO — информация о ходе выполнения программы.

WARNING — предупреждения.

ERROR — сообщения об ошибках.

Логирование настраивается функцией setup_logging() в main.py.

Сообщения выводятся в консоль и записываются в data/app.log.

Формат записи:

[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение

1. Запуск программы без verbose
python3 main.py -i data/input.json -o data/output.json -m checkout


2. Запуск с verbose (DEBUG)
python3 main.py -i data/input.json -o data/output.json -m checkout -v


3. Проверка остальных режимов
Discount:
python3 main.py -i data/input.json -o data/discount.json -m discount


Filter:
python3 main.py -i data/input.json -o data/filter.json -m filter


Checkout с verbose:
python3 main.py -i data/input.json -o data/checkout_verbose.json -m checkout -v


4. Запуск всех тестов
Без подробного вывода:
python3 -m unittest discover -s tests


С подробным выводом:
python3 -m unittest discover -s tests -v


5. Профилирование cProfile
Обычный запуск с профилированием (сейчас cProfile.run('main()') уже добавлен в main.py):
python3 main.py -i data/input.json -o data/profile_output.json -m checkout


Отдельный файл профиля:
python3 -m cProfile -o profile.prof main.py -i data/input.json -o data/profile_output.json -m checkout


Показать топ-20 функций по накопленному времени:
python3 -c "import pstats; pstats.Stats('profile.prof').sort_stats('cumulative').print_stats(20)"


6. Профилирование timeit
Измерение функции применения скидки на трёх товарах:
python3 -m timeit -n 100000 -r 5 -s "from productscli.factories.transformers import create_discount_applier; products = [{'name': 'Phone', 'price': 1000}, {'name': 'Laptop', 'price': 2000}, {'name': 'Tablet', 'price': 500}]; apply_discount = create_discount_applier(10)" "apply_discount(products)"


7. Проверка логов
Последние 20 записей:
tail -n 20 data/app.log


Поиск уровней логирования:
grep -E "\[DEBUG\]|\[INFO\]|\[WARNING\]|\[ERROR\]" data/app.log


8. Проверка отсутствия print()
grep -R -n "print(" src/
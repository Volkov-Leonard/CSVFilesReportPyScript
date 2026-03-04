# CSVFilesReportPyScript

Консольный инструмент на Python для чтения CSV-файлов и создания табличных отчетов в консоли.

## :clipboard: Возможности

* CSVFilesReportPyScript: Чтение файлов в формате .csv и создание таблиц на основе данных из этих файлов.

* Несколько режимов: Формирование различных отчетов в зависимости от выбранного типа отчета.
  
* Пользовательские отчеты: Легко добавляйте собственные отчеты, используя конструкцию `match: case`.

## :scroll: Установка

* `Python 3.12` или выше
* `tabulate 0.9`
* `pytest 9.0.2`
* `pytest_cov 7.0.0`

## Ручная установка
```bash
git clone https://github.com/Volkov-Leonard/CSVFilesReportPyScript.git
cd CSVFilesReportPyScript
```

## Установка зависимостей для скрипта
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## :computer: Использование

### Базовый синтаксис

```bash
python script.py --files <файлы> --report <тип-отчета>
```

### Обязательные аргументы

* `--files` (`-f`): Путь(и) к CSV-файлам для обработки.
* `--report` (`-r`): Тип отчета для создания таблицы.

## Пример

Простая таблица с информацией о населении из двух файлов.
#### Ввод:

```bash
python script.py --files '.\data\economic1.csv' '.\data\economic2.csv' --report 'average-population'
```

#### Вывод:

```text
+----+---------------+--------------+
|    | continent     |   population |
+====+===============+==============+
|  1 | South America |       215    |
+----+---------------+--------------+
|  2 | Asia          |       132.22 |
+----+---------------+--------------+
|  3 | North America |       127    |
+----+---------------+--------------+
|  4 | Oceania       |        26    |
+----+---------------+--------------+
|  5 | Europe        |        24.78 |
+----+---------------+--------------+
```

## Структура проекта

```text
src/
├── data/
│   ├── economic1.csv
│   └── economic2.csv
├── modules/
│   ├── __init__.py
│   ├── argParser.py
│   └── readerCSV.py
├── tests/
│   ├── data/
│   │   ├── test.csv
│   │   ├── test1.csv
│   │   ├── test2.csv
│   │   ├── test3.csv
│   │   ├── test4.xls
│   │   ├── test5.txt
│   │   └── test6.py
│   └── pytest_readerCSV.py
├── script.py
├── README.md
├── README-RU.md
└── requirements.txt
```

## Описание модулей

* `argParser.py`: Файл со структурой парсера аргументов.
* `readerCSV.py`: Файл с кодом для чтения CSV-файлов и создания таблиц отчетов.
* `pytest_readerCSV.py`: Файл с тестовыми утверждениями для `pytest`.
* `script.py`: Файл с точкой входа в программу.

## Автор
[Volkov-Leonard](https://github.com/Volkov-Leonard)

## [EN](https://github.com/Volkov-Leonard/CSVFilesReportPyScript/blob/main/README.md)

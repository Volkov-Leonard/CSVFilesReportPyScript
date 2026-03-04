# CSVFilesReportPyScript

A Python command-line tool for reading csv-files and make tabular report in console.

## :clipboard: Features

* CSVFilesReportPyScript: Read files with .csv format and makes tables from data of those files.

* Multiple Settings: Make different reports, depending on given report type.
  
* Custom Reports: Easily add your own reports using the `match: case` structure.

## :scroll: Installation

* `Python 3.12` or higher
* `tabulate 0.9`
* `pytest 9.0.2`
* `pytest_cov 7.0.0`

## Manual Instalation
```bash
git clone https://github.com/Volkov-Leonard/CSVFilesReportPyScript.git
cd CSVFilesReportPyScript
```

## Instalation requirements for script
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```


## :computer: Usage

### Basic Syntax

```bash
python script.py --files <files> --report <report-type>
```

### Required Arguments

* `--files` (`-f`): CSV File(-s) adress(-es) needed to read.
* `--report` (`-r`): Report type for table creation.

## Example

Simple table with population info from two files.
#### Input:

```bash
python script.py --files '.\data\economic1.csv' '.\data\economic2.csv' --report 'average-population'
```

#### Output:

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

## Project Structure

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

## Modules Descriptions

* `argParser.py`: File with parser structure.
* `readerCSV.py`: File with code for read CSV files and create report table.
* `pytest_readerCSV.py`: File with testing asserts for `pytest`.
* `script.py`: File with entry point to the program.

## Author
[Volkov-Leonard](https://github.com/Volkov-Leonard)

## [RU](https://github.com/Volkov-Leonard/CSVFilesReportPyScript/blob/main/README-RU.md)

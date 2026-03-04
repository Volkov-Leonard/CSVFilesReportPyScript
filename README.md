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
``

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

```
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

```
src/
│   README.md
│   script.py
├───
├───data
├───modules
│   └───__pycache__
└───tests
    ├───.pytest_cache
    │   └───v
    │       └───cache
    ├───data
    └───__pycache__
```

## Module Descriptions

* `argParser.py`: 
* `readerCSV.py`:
* `tests\oytest_readerCSV.py`:
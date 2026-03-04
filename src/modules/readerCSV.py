from typing import Any
import os
import csv
from tabulate import tabulate


class GetReport:
    def __init__(self, files: list[str], report_type: str) -> None:
        self.files = files
        self.report_type = report_type
        self._file_validate()
        self._set_params()

    def _file_validate(self) -> None: # Проверка на ошибки в полученных данных
        for f in self.files: 
            if os.path.splitext(f)[1] == '':
                raise Exception('Требуется файл с расширением csv для прочтения!')
            elif os.path.splitext(f)[1] != '.csv': 
                raise Exception(f'Требуется файл с расширением csv! Указан файл с расширением {os.path.splitext(f)[1]}.')
            else: pass
 
    def _set_params (self) -> None: # Поиск по названию отчёта и проверка на ошибки.
        match self.report_type: 
            case 'average-gdp': 
                self.name = 'country'
                self.value = 'gdp'
            case 'average-gdp-growth':
                self.name = 'country'
                self.value = 'gdp_growth'
            case 'average-inflation':
                self.name = 'country'
                self.value = 'inflation'
            case 'average-unemployment':
                self.name = 'country'
                self.value = 'unemployment'
            case 'average-population':
                self.name = 'continent'
                self.value = 'population'
            # Чтобы добавить отчёт используйте схему закомментированную ниже:
            # case '<нужное-название-отчёта>':
            #    self.name = '<название-колонки-названия-страны-или-материка>'
            #    self.value = '<название-необходимых-данных-для-расчёта>'
            case '':
                raise Exception(f'Не указан вариант отчёта!') 
            case _:
                # PS. Лично я не понял, что подразумевалось под созданием отчётов от чистой записи в --report, так что обозначаю это так.
                raise Exception(f'Такой отчёт не определён! Настройте readerCSV.py для создания отчёта с названием {self.report_type}.') 
            
    def read_from_csv_files(self) -> dict[Any, str]:

        result_of_read = {}
        for file in self.files:
            with open(file) as f:
                dictreader = csv.DictReader(f)
                sums = {} # Словарь для сумм какого-либо "показателя" у стран/материков
                counts = {} # Словарь для счётчика повторений стран/материков

                for row in dictreader:
                    country = row[f'{self.name}']
                    gdp = float(row[f'{self.value}'])
                    if country not in sums: # Условие, при выполнении которого создаётся новый ключ в словарях
                        sums[country] = 0.0
                        counts[country] = 0
                    sums[country] += gdp
                    counts[country] += 1

            for country in sums: # Формируем словарь из полученных данных
                result_of_read[country] = round(sums[country] / counts[country], 2)

            result_dict_of_read = dict(sorted(result_of_read.items(), key=lambda item: float(item[1]), reverse=True)) # Сортируем по убыванию
            result_dict_of_read = {key: str(value) for key, value in result_dict_of_read.items()} # Преобразуем числовые значения в строчные
        return  result_dict_of_read
    
    def get_table(self) -> str: # Строим таблицу по обработанному выше списку
        dct = self.read_from_csv_files()
        table_data = []
        table_top = [f'{self.name}', f'{self.value}']

        for key, item in dct.items():
            table_data.append([key, item])
        result = tabulate(table_data, headers=table_top, tablefmt="grid", showindex=range(1, len(table_data) + 1))

        return result

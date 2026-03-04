import sys
import os
import pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from modules.readerCSV import GetReport

base_dir = os.path.dirname(__file__)
file1 = os.path.join(base_dir, 'data', 'test.csv')
file2 = os.path.join(base_dir, 'data', 'test2.csv')
file3 = os.path.join(base_dir, 'data', 'test3.csv')
file4 = os.path.join(base_dir, 'data', 'test4.xls')
file5 = os.path.join(base_dir, 'data', 'test5.txt')
file6 = os.path.join(base_dir, 'data', 'test6.py')
file_with_mixed_data = os.path.join(base_dir, 'data', 'test1.csv')
no_file = ''

def test_average_inflation():
    test_rep = GetReport([file1, file2], 'average-inflation')
    assert test_rep.read_from_csv_files() == {'Argentina': '88.3', 'Turkey': '48.6', 'Nigeria': '20.17', 'Egypt': '14.37', 'Poland': '10.17', 'Colombia': '8.23', 'Chile': '7.67', 'Mexico': '6.37', 'South Africa': '5.87', 'Netherlands': '5.57', 'Spain': '4.9', 'Indonesia': '3.17', 'Vietnam': '2.83', 'UAE': '2.67', 'Saudi Arabia': '2.63', 'Switzerland': '1.87'}

def test_average_gdp():
    test_rep = GetReport([file1, file2], 'average-gdp')
    assert test_rep.read_from_csv_files() == {'Mexico': '1584.0', 'Spain': '1468.0', 'Indonesia': '1262.0', 'Netherlands': '1040.0', 'Turkey': '1009.67', 'Saudi Arabia': '1003.0', 'Switzerland': '820.0', 'Poland': '673.33', 'Argentina': '606.67', 'Egypt': '456.67', 'UAE': '456.67', 'South Africa': '401.33', 'Nigeria': '390.33', 'Vietnam': '370.0', 'Colombia': '333.33', 'Chile': '320.0'}

def test_average__and_valid_file_count_is_1():
    test_rep = GetReport([file1], 'average-unemployment')
    assert test_rep.read_from_csv_files() == {'South Africa': '33.47', 'Spain': '13.3', 'Turkey': '10.6', 'Argentina': '7.27', 'Indonesia': '5.93', 'Saudi Arabia': '5.33', 'Nigeria': '5.3', 'Mexico': '3.43'}

def test_average_population_and_valid_files_count_is_2():
    test_rep = GetReport([file1, file2], 'average-population')
    assert test_rep.read_from_csv_files() == {'North America': '128.0', 'Africa': '105.0', 'Asia': '54.0', 'South America': '36.0', 'Europe': '21.67'}

def test_average_gdp_growth_and_valid_files_count_is_3():
    test_rep = GetReport([file1, file2, file3], 'average-gdp-growth')
    assert test_rep.read_from_csv_files() == {'Turkey': '6.8', 'Bangladesh': '6.67', 'Colombia': '6.53', 'Israel': '6.03', 'Peru': '5.93', 'Kenya': '5.47', 'Vietnam': '5.37', 'UAE': '5.0', 'Chile': '4.9', 'Spain': '4.8', 'Poland': '4.8', 'Argentina': '4.77', 'Indonesia': '4.67', 'Egypt': '4.63', 'Mexico': '4.0', 'Saudi Arabia': '3.53', 'Nigeria': '3.27', 'Netherlands': '3.17', 'New Zealand': '3.07', 'Norway': '2.9', 'Switzerland': '2.63', 'South Africa': '2.4', 'Thailand': '2.2', 'Czech Republic': '2.2'}

def test_more_than_three_years_data_and_unsorted_years_and_countries():
    test_rep = GetReport([file_with_mixed_data],'average-gdp')
    assert test_rep.read_from_csv_files() == {'United States': '23116.67', 'China': '16048.33', 'Germany': '4076.67', 'Brazil': '1828.33', 'Nigeria': '401.67'}

def test_invalid_files():
    with pytest.raises(Exception, match=r"Требуется файл с расширением csv! Указан файл с расширением .xls."):
        GetReport([file4, file1, file3], 'average-unemployment')

def test_invalid_files2():
     with pytest.raises(Exception, match=r"Требуется файл с расширением csv! Указан файл с расширением .txt."):
        GetReport([file5, file1, file3], 'average-unemployment')

def def_test_invalid_files3():
     with pytest.raises(Exception, match=r"Требуется файл с расширением csv! Указан файл с расширением .py."):
        GetReport([file6, file1, file3], 'average-unemployment')

def test_no_report_type():
    with pytest.raises(Exception, match=r"Не указан вариант отчёта!"):
        GetReport([file1], '')

def test_no_file():
    with pytest.raises(Exception, match=r"Требуется файл с расширением csv для прочтения!"):
        GetReport([no_file], 'average-unemployment')

def test_invalid_report_type():
    with pytest.raises(Exception, match=r"Такой отчёт не определён! Настройте readerCSV.py для создания отчёта с названием hehehe."):
        GetReport([file1], 'hehehe')
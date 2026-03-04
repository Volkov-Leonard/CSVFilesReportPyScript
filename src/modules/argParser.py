import argparse

def build_arg_parser() -> argparse.ArgumentParser:

    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        description="Обрабатываем csv-файлы и показываем среднее значение полей в отчётном файле"
    )

    parser.add_argument("-f", "--files",
                        required=True,
                        help="Укажите файл(-ов) для обработки (с расширением csv)",
                        nargs="+"
                        )

    parser.add_argument("-r", "--report",
                        required=True,
                        help="Укажите название отчётного файла"
                        )


    return parser
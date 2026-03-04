from modules.argParser import build_arg_parser
from modules.readerCSV import GetReport

if __name__ == '__main__':
    parser = build_arg_parser()
    args = parser.parse_args()
    files = args.files
    report = args.report
    rep = GetReport(files, report)
    print(rep.get_table())
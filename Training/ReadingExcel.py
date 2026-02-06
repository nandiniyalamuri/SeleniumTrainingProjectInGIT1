import xlrd

path = r'/Training/TrainigExcel.xls'

workbook = xlrd.open_workbook(path)

worksheet = workbook.sheet_by_name('Sample')

rows = worksheet.get_rows()

for ele in rows:
    print(ele[0].value)
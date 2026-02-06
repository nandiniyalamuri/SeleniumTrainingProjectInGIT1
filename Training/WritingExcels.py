from openpyxl import Workbook

workbook= Workbook()

worksheet = workbook.active
worksheet.title = "Sample"

data_list = [[1,2,3,4,5],[6,7,8,9,0],['a','b','c','d','e'],['f','g','h','i','j']]

for data in data_list:
    worksheet.append(data)

workbook.save('TrainigExcel.xls')


from docs_creator import creator
from excel_collector import collector, is_ap
from folder_cleaner import clean
import openpyxl as op


filepath_1 = 'Должники по помещениям.xlsx'
excel_book_1 = op.open(filename=filepath_1, data_only=True)
excel_sheet_1 = excel_book_1['debts2']
max_row = excel_sheet_1.max_row
template_path = 'Templates/template_apartment.docx' if is_ap else 'Templates/template_cottage.docx'

clean('Results')

for row in range(2, max_row + 1):
    creator(collector(row), template_path)
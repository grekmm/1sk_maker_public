import openpyxl as op


base_book = op.open(filename='Base/base.xlsx', data_only=True)
base_sheet = base_book['Лист1']

def base_searcher(address):
    for n in range(1, base_sheet.max_row + 1):
         if base_sheet.cell(row=n, column=3).value == address:
             return dict(
                 full_base_addr=f'{base_sheet.cell(row=n, column=2).value}, {address}',
                 company = base_sheet.cell(row=n, column=4).value,
                 company_data = base_sheet.cell(row=n, column=5).value,
                 company_address = base_sheet.cell(row=n, column=6).value,
                 district = base_sheet.cell(row=n, column=7).value,
                 district_address = base_sheet.cell(row=n, column=8).value
             )
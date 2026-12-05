"""collector возвращает словарь вставок"""
import decimal
import openpyxl as op
import datetime
from base_search import base_searcher
from gosp_calc import gosp_calculator
from minus_month_function import minus_month
from columns import columns, columns_list

excel_book_1 = op.open(filename='Должники по помещениям.xlsx', data_only=True)
excel_sheet_1 = excel_book_1['debts2']

"""Словарь номеров нужных колонок по названию из columns.column_list"""

columns_dict = columns(excel_sheet_1)
print(columns_dict)

"""Является ли адрес квартирой? Иногда в файле excel в "пустом" столбце есть пробелы"""

is_ap = excel_sheet_1.cell(row=2, column=columns_dict['Дом']).value != ' '

print(f'appartment: {is_ap}')

"""Определение адреса - улица для коттеджей и улица+дом для квартир"""

base_addr = f'{excel_sheet_1.cell(row=2, column=columns_dict["Улица"]).value}, {excel_sheet_1.cell(row=2, column=columns_dict["Дом"]).value}' if is_ap else \
    f'{excel_sheet_1.cell(row=2, column=columns_dict["Улица"]).value}'

print(base_addr)

"""Поиск данных по УК и участку в Base/base.xlsx. Разным адресам соответствуют разные УК и судебные участки"""

print('Тип объекта:', 'МКД' if is_ap else 'Частный дом')
print('Искомый адрес:', repr(base_addr))
base = base_searcher(base_addr)
full_base_addr = base['full_base_addr']
company = base['company']
company_data = base['company_data']
company_address = base['company_address']
district = base['district']
district_address = base['district_address']

"""n - номер строки в excel"""

def collector(n):
    end_debt_date = excel_sheet_1.cell(row=n, column=columns_dict['Дата пени']).value.date()
    start_debt_date = (minus_month(end_debt_date, excel_sheet_1.cell(row=n, column=columns_dict['Кол-во\nмес\nпроср.']).value) - datetime.timedelta(days=end_debt_date.day - 1))
    start_penalties_date = (minus_month(end_debt_date, excel_sheet_1.cell(row=n, column=columns_dict['Кол-во\nмес\nпроср.']).value - 1) - datetime.timedelta(days=end_debt_date.day - 10))
    return dict(
        full_base_addr = full_base_addr,

        company = company,

        company_data = company_data,

        company_address = company_address,

        district = district,

        district_address = district_address,

        name = excel_sheet_1.cell(row=n, column=columns_dict['ФИО плательщика']).value,

        address = f'{excel_sheet_1.cell(row=n, column=columns_dict["Улица"]).value}, {excel_sheet_1.cell(row=n, column=columns_dict["Дом"]).value}, {excel_sheet_1.cell(row=n, column=columns_dict["Помещение"]).value}'.replace('/', '.') if is_ap else
        f'{excel_sheet_1.cell(row=n, column=columns_dict["Улица"]).value}, {excel_sheet_1.cell(row=n, column=columns_dict["Помещение"]).value}'.replace('/', '.'),

        debt = str(decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Итого\nдолг']).value).quantize(decimal.Decimal('1.00'))),

        penalties = str(decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Сумма пени']).value).quantize(decimal.Decimal('1.00'))),

        gosp = str(decimal.Decimal(gosp_calculator(excel_sheet_1.cell(row=n, column=columns_dict['Итого\nдолг']).value)/2).quantize(decimal.Decimal('1.00'))),

        isk_price = str(decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Итого\nдолг']).value).quantize(decimal.Decimal('1.00'))
                    + decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Сумма пени']).value).quantize(decimal.Decimal('1.00'))),

        sum_price = str(decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Итого\nдолг']).value).quantize(decimal.Decimal('1.00'))
                    + decimal.Decimal(excel_sheet_1.cell(row=n, column=columns_dict['Сумма пени']).value).quantize(decimal.Decimal('1.00'))
                    + decimal.Decimal(gosp_calculator(excel_sheet_1.cell(row=n, column=columns_dict['Итого\nдолг']).value)/2).quantize(decimal.Decimal('1.00'))),

        current_date = datetime.datetime.now(tz=None).date().strftime('%d.%m.%Y'),

        start_debt_date = start_debt_date.strftime('%d.%m.%Y'),

        end_debt_date = end_debt_date.strftime('%d.%m.%Y'),

        start_penalties_date = start_penalties_date.strftime('%d.%m.%Y'),

        passport = excel_sheet_1.cell(row=n, column=columns_dict['Паспорт']).value
    )

print(collector(2))
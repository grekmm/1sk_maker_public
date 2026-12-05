"""Названия колонок в excel файле"""

columns_list = [
    'ЛС',
    'Улица',
    'Дом',
    'Помещение',
    'ФИО плательщика',
    'Кол-во\nмес\nпроср.',
    'Итого\nдолг',
    'Сумма пени',
    'Дата пени',
    'Паспорт'
]

def columns(sheet) -> dict :
    result = dict()
    for i in range(len(columns_list)):
        for n in range(1, 50):
            if sheet.cell(row=1, column=n).value == columns_list[i]:
                result.update({columns_list[i]: n})
                break
    return result

if __name__ == '__main__':
    print()
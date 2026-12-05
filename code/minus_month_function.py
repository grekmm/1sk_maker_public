import datetime

def minus_month(date_value: datetime.date, mon: int):
    less = date_value.month <= mon % 12
    return datetime.date(year=date_value.year - mon//12 - less, month=date_value.month + less*12 - mon % 12, day=date_value.day)

if __name__ == '__main__':
    example = datetime.date(2026, 1, 30)

    print(minus_month(example, 1))
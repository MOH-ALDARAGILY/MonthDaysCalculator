def is_leap(_year):
    if _year % 4 == 0:

        if _year % 100 == 0:
            if _year % 400 == 0:
                return True

            else:
                return False

        return True

    else:
        return False


def february_shift():

    _year = int(input("Year: "))
    if is_leap(_year):
        return 1

    return 0


def days_in_month(_month):

    month_days = {
        1: 31,
        2: 28,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31,
    }

    _days = month_days[_month]

    if _month == 2:
        _days += february_shift()

    return _days


month = int(input("Month: "))
days = days_in_month(month)

print(f"Days: {days}")

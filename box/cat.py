# Импорт модуля
from datetime import datetime
from datetime import date as current_date

# Объявляем, запрашиваем и проверяем корректность переменных
while True:
    while True:
        date = int(input("Введите день рождения: "))
        if 1 <= date <= 31:
            break
        else:
            print("Ошибка. Введите день рождения используя числа от 1 до 31")

    while True:
        month = int(input("Введите месяц рождения: "))
        if 1 <= month <= 12:
            break
        else:
            print("Ошибка. Введите месяц рождения используя числа от 1 до 12")

    while True:
        year = int(input("Введите год рождения: "))
        if 1900 <= year <= 2026:
            break
        else:
            print("Ошибка. Введите год рождения, выбрав год из указанного диапазона 1900 ... 2026")

# Проверяем високосный год
    def leap_year(year):
        if year % 400 == 0:
            return True
        elif year % 100 == 0:
            return False
        elif year % 4 == 0:
            return True
        else:
            return False

# Проверяем количество дней в месяце
    def data_true(date, month, year):
        if month == 2 and leap_year(year):
            if date <= 29:
                return True
            else:
                print("Ошибка! В феврале високосного года максимум 29 дней.")
                return False
        elif month == 2 and not leap_year(year):
            if date <= 28:
                return True
            else:
                print("Ошибка! В феврале невисокосного года максимум 28 дней.")
                return False
        elif month in [4, 6, 9, 11]:
            if date <= 30:
                return True
            else:
                print("Ошибка! В этом месяце только 30 дней.")
                return False
        elif month in [1, 3, 5, 7, 8, 10, 12]:
            if date <= 31:
                return True
            else:
                print("Ошибка! В этом месяце только 31 день.")
                return False
        else:
            print(" Ошибка! Неправильный месяц.")
            return False

# Определяем день недели
    def what_week(date, month, year):
        weekdays = ["понедельник", "вторник", "среда", "четверг",
                    "пятница", "суббота", "воскресенье"]
        birthday = datetime(year, month, date)
        date_number = birthday.weekday()
        return weekdays[date_number]

# Узнаем возраст
    def which_age(date, month, year):
        today = current_date.today()
        age = today.year - year
        if (month, date) > (today.month, today.day):
            age -= 1
        return age

# Вывод дня рождения звездочками
    def paint_stars(date, month, year):
        digits = {
            '0': [" *** ", "*   *", "*   *", "*   *", " *** "],
            '1': ["  *  ", " **  ", "  *  ", "  *  ", "*****"],
            '2': [" *** ", "*   *", "   * ", "  *  ", "*****"],
            '3': [" *** ", "*   *", "  ** ", "*   *", " *** "],
            '4': ["*   *", "*   *", "*****", "    *", "    *"],
            '5': ["*****", "*    ", "**** ", "    *", "**** "],
            '6': [" *** ", "*    ", "**** ", "*   *", " *** "],
            '7': ["*****", "    *", "   * ", "  *  ", "  *  "],
            '8': [" *** ", "*   *", " *** ", "*   *", " *** "],
            '9': [" *** ", "*   *", " ****", "    *", " *** "]
        }

        date_str = str(date).zfill(2)
        month_str = str(month).zfill(2)
        year_str = str(year)
        lines = [""] * 5

        for d in date_str:
            for i in range(5):
                lines[i] += digits[d][i] + "  "
        for i in range(5):
            lines[i] += "   "

        for m in month_str:
            for i in range(5):
                lines[i] += digits[m][i] + "  "
        for i in range(5):
            lines[i] += "   "

        for y in year_str:
            for i in range(5):
                lines[i] += digits[y][i] + "  "

        print("\nДата дня рождения звездочками:")
        for line in lines:
            print(line)

    if data_true(date, month, year):
        is_leap = leap_year(year)
        leap_text = "високосный год" if is_leap else "не високосный год"
        weekday = what_week(date, month, year)
        age = which_age(date, month, year)

        print(f"\n{'='*50}")
        print(f"Дата рождения: {date}.{month}.{year}")
        print(f"День недели: {weekday}")
        print(f"Этот год {leap_text}")
        print(f"Вам {age} лет")
        print(f"{'='*50}\n")

        paint_stars(date, month, year)
        print()

        again = input("Хотите ввести ещё одну дату? (да/нет): ").lower()
        if again != 'да':
            print("Конец программы.")
            break
        else:
            print("\n" + "="*50 + "\n")
    else:
        print("Попробуйте ещё раз с самого начала.\n")
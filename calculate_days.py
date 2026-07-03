from datetime import datetime


def get_days_from_today(date):
    """
    Розраховує кількість днів між заданою датою і поточною датою.

    :param date: рядок з датою у форматі 'YYYY-MM-DD'
    :return: кількість днів між поточною датою і заданою датою
    """

    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()

        difference = today - given_date

        return difference.days

    except ValueError:
        print("Неправильний формат дати. Використовуйте формат 'YYYY-MM-DD'.")
    
print(get_days_from_today("2026-07-01"))
print(get_days_from_today("2030-01-01"))
print(get_days_from_today("2020/10/09"))
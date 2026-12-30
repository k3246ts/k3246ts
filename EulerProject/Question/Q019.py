'''
Created on 2026. 12. 30.

Counting Sundays
Problem 19
You are given the following information, but you may prefer to do some research for yourself.

- 1 Jan 1900 was a Monday.
- Thirty days has September,
  April, June and November.
  All the rest have thirty-one,
  Saving February alone,
  Which has twenty-eight, rain or shine.
  And on leap years, twenty-nine.
- A leap year occurs on any year evenly divisible by 4, but not on a century unless it is divisible by 400.

How many Sundays fell on the first of the month during the twentieth century (1 Jan 1901 to 31 Dec 2000)?

Answer 171
'''


def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def days_in_month(year, month):
    if month in (4, 6, 9, 11):
        return 30
    if month == 2:
        return 29 if is_leap_year(year) else 28
    return 31


def count_first_of_month_sundays(start_year=1901, end_year=2000):
    if start_year < 1900:
        raise ValueError("start_year must be >= 1900")
    if end_year < start_year:
        raise ValueError("end_year must be >= start_year")

    # 0 = Sunday, 1 = Monday, ..., 6 = Saturday; 1 Jan 1900 was a Monday.
    day_of_week = 1
    sundays = 0

    for year in range(1900, end_year + 1):
        for month in range(1, 13):
            if year >= start_year and day_of_week == 0:
                sundays += 1
            day_of_week = (day_of_week + days_in_month(year, month)) % 7

    return sundays


def solve(start_year=1901, end_year=2000):
    return count_first_of_month_sundays(start_year, end_year)


if __name__ == "__main__":
    print(solve())

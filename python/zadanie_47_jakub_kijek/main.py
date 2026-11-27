# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

from datetime import date

year = int(input("year: "))
week = int(input("week: "))

monday = date.fromisocalendar(year, week, 1)

print(monday.ctime())

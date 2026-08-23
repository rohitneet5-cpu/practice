# Age ccalculator

birth_year = int(input("Enter your birth age: "))

import datetime

current_year = datetime.date.today().year

age = current_year - birth_year

print("Age:", age)

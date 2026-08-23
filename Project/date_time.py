# Current date and time

import datetime

now = datetime.datetime.now()

print("Current date and time:", now)

# only date

import datetime 

today = datetime.date.today()

print("Current date:", today)

# parts of date

import datetime

today = datetime.date.today()

print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

# BIrthday 

import datetime

birthday = datetime.date(2000, 5, 2)

print("Birthday =", birthday)


# format date

import datetime

today = datetime.datetime.now()

formatted = today.strftime("%d-%m-%Y")

print(formatted)


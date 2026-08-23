# studdent csv database 

import csv

name = input("Enter name: ")
age = input("Enter age: ")
city = input("Enter city: ")

with open("student.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "Age", "City"])
    writer.writerow([name, age, city])

print("Data saved successfully")

with open("student.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)

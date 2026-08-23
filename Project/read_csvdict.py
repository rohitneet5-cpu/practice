# Read csv as dict

import csv

with open("student.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print("Name:", row["Name"])
        print("Age:", row["Age"])
        print("City:", row["City"])
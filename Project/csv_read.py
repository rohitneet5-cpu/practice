import csv 

with open("student.csv", "r") as file:

    reader = csv.reader(file)   # to read csv

    for row in reader:
        print(row)
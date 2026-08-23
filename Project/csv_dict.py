# Dict to CSV

import csv 

student = {
    "Name": "Rohit",
    "Age": 25,
    "City": "Surat"
}

with open("stuent.csv", "w", newline="") as file:

    fields = ["Name", "Age", "City"]

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerow(student)

print("Student data saved")
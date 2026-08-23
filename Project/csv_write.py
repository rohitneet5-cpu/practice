import csv

with open("student.csv", "w", newline="") as file:

    writer = csv.writer(file)    # to write csv

    writer.writerow(["Name", "Age", "City"])   # add a row in csv

    writer.writerow(["Rohit", 20, "Surat"])
    writer.writerow(["Aman", 22, "Delhi"])

print("CSV file created successfully!")
import json

student = {
    "name": "Rohit",
    "age": 26,
    "city": "Surat"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Data saved successfully")

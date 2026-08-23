import json

student = {}

student["name"] = input("Enter name: ")
student["age"] = input("Enter age: ")
student["city"] = input("Enter city: ")

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("Data saved successfully")

with open("student.json", "r") as file:
    student = json.load(file)

print(student) 
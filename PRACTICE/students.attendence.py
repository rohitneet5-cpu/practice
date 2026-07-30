students = []

for i in range(10):
    name = input("Enter student name: ")
    students.append(name)
    
print("Today's Attendance")
for name in students:
    print(name)
    
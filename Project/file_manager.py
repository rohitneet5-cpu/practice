import os

print("Current folder:", os.getcwd())

print("Files and folder:")
print(os.listdir())

if not os.path.exists("PythonPractice"):
    os.mkdir("PythonPractice")
    print("PythonPractice folder created.")
else:
    print("PythonPractice already exists")
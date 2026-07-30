"""
Student Management System
Yeh program Python ka standard structure follow karta hai:
1. Imports
2. Constants
3. Global variables (agar zaroori ho)
4. Function definitions
5. Class definitions
6. Main execution block
"""

# ============================================================
# 1. IMPORTS - Sabse pehle jo bhi library/module chahiye
# ============================================================
import json
import os
from datetime import datetime


# ============================================================
# 2. CONSTANTS - Fixed values jo pure program mein use hongi
# ============================================================
PASS_MARKS = 33
MAX_MARKS = 100
DATA_FILE = "students_data.json"
GRADE_A = 90
GRADE_B = 75
GRADE_C = 60


# ============================================================
# 3. GLOBAL VARIABLES - Kam se kam use karo, sirf jab zaroori ho
# ============================================================
total_students_added = 0


# ============================================================
# 4. FUNCTION DEFINITIONS - Helper functions pehle
# ============================================================

def calculate_grade(marks):
    """Marks ke hisaab se grade return karta hai"""
    if marks >= GRADE_A:
        return "A"
    elif marks >= GRADE_B:
        return "B"
    elif marks >= GRADE_C:
        return "C"
    elif marks >= PASS_MARKS:
        return "D"
    else:
        return "Fail"


def validate_marks(marks):
    """Check karta hai ki marks valid range mein hain ya nahi"""
    if not isinstance(marks, (int, float)):
        return False
    if marks < 0 or marks > MAX_MARKS:
        return False
    return True


def get_current_timestamp():
    """Current date-time return karta hai (record ke saath save karne ke liye)"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def save_to_file(data, filename=DATA_FILE):
    """Student data ko JSON file mein save karta hai"""
    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        return True
    except IOError as e:
        print(f"Error saving file: {e}")
        return False


def load_from_file(filename=DATA_FILE):
    """JSON file se student data load karta hai"""
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error loading file: {e}")
        return []


# ============================================================
# 5. CLASS DEFINITIONS - Functions ke baad, OOP structure
# ============================================================

class Student:
    """Ek single student ko represent karta hai"""

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        self.grade = calculate_grade(marks)
        self.added_on = get_current_timestamp()

    def to_dict(self):
        """Student object ko dictionary mein convert karta hai (JSON save ke liye)"""
        return {
            "name": self.name,
            "marks": self.marks,
            "grade": self.grade,
            "added_on": self.added_on
        }

    def display(self):
        """Student ki details print karta hai"""
        print(f"Name: {self.name} | Marks: {self.marks} | Grade: {self.grade}")


class StudentManager:
    """Multiple students ko manage karne ke liye class"""

    def __init__(self):
        self.students = []

    def add_student(self, name, marks):
        """Naya student add karta hai (validation ke saath)"""
        global total_students_added

        if not name.strip():
            print("Error: Naam khali nahi ho sakta")
            return False

        if not validate_marks(marks):
            print(f"Error: Marks 0 se {MAX_MARKS} ke beech hone chahiye")
            return False

        new_student = Student(name, marks)
        self.students.append(new_student)
        total_students_added += 1
        print(f"Student '{name}' successfully add ho gaya")
        return True

    def show_all_students(self):
        """Sabhi students ki list dikhata hai"""
        if not self.students:
            print("Koi student nahi mila")
            return

        print("\n--- All Students ---")
        for student in self.students:
            student.display()

    def get_class_average(self):
        """Class ka average marks nikalta hai"""
        if not self.students:
            return 0
        total = sum(s.marks for s in self.students)
        return round(total / len(self.students), 2)

    def save_all(self):
        """Sabhi students ka data file mein save karta hai"""
        data = [s.to_dict() for s in self.students]
        if save_to_file(data):
            print(f"Data '{DATA_FILE}' mein save ho gaya")


# ============================================================
# 6. MAIN EXECUTION BLOCK - Sabse aakhri mein
# ============================================================

def main():
    """Program ka main entry point"""
    manager = StudentManager()

    # Kuch students add kar rahe hain
    manager.add_student("Rahul Sharma", 85)
    manager.add_student("Priya Patel", 92)
    manager.add_student("Aman Verma", 45)
    manager.add_student("", 70)          # Invalid: khali naam
    manager.add_student("Sneha Roy", 150)  # Invalid: marks range se bahar

    # Sabhi students dikhana
    manager.show_all_students()

    # Class average nikalna
    average = manager.get_class_average()
    print(f"\nClass Average: {average}")
    print(f"Total students added: {total_students_added}")

    # Data ko file mein save karna
    manager.save_all()


if __name__ == "__main__":
    main()
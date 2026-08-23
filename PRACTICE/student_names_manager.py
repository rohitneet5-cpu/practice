"""
Student Name Manager
---------------------
This program saves student names to a file
and displays them later.

Concepts used:
- Functions
- Loops
- Lists
- File Handling
- Input / Output
"""

FILENAME = "students.txt"


def add_student():
    """Takes a name as input from the user."""
    name = input("Enter student name: ").strip()
    if name == "":
        print("Warning: Empty name will not be saved.\n")
        return None
    return name


def save_students_to_file(names_list):
    """Appends all names from the list into the file."""
    with open(FILENAME, "a") as file:
        for name in names_list:
            file.write(name + "\n")
    print(f"Saved {len(names_list)} name(s) to '{FILENAME}'.\n")


def load_students_from_file():
    """Reads all names from the file and returns them as a list."""
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                name = line.strip()
                if name:
                    students.append(name)
    except FileNotFoundError:
        # File hasn't been created yet
        pass
    return students


def display_students():
    """Displays all saved students with numbering."""
    students = load_students_from_file()

    if not students:
        print("No students saved yet.\n")
        return

    print("\nSaved Students List:")
    print("-" * 25)
    for index, name in enumerate(students, start=1):
        print(f"{index}. {name}")
    print("-" * 25)
    print(f"Total students: {len(students)}\n")


def add_multiple_students():
    """Runs a loop to let the user add multiple students at once."""
    new_students = []

    while True:
        name = add_student()
        if name:
            new_students.append(name)

        again = input("Add another student? (yes/no): ").strip().lower()
        if again != "yes":
            break

    if new_students:
        save_students_to_file(new_students)
    else:
        print("No new student was added.\n")


def show_menu():
    """Prints the menu options on screen."""
    print("=" * 35)
    print("     STUDENT NAME MANAGER")
    print("=" * 35)
    print("1. Add new student")
    print("2. View all students")
    print("3. Exit")
    print("=" * 35)


def main():
    """Main loop of the program — keeps running until user exits."""
    while True:
        show_menu()
        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            add_multiple_students()
        elif choice == "2":
            display_students()
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
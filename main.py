"""
Student Management System
A simple console app to manage student records (CRUD + search).
Author: Biswesh Dash
"""

import json
import os
import sys

# Save data next to the script (or the .exe when built with PyInstaller)
BASE_DIR = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "students.json")


def load_students():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Warning: could not read data file. Starting fresh.")
    return {}


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4, ensure_ascii=False)


def get_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_age(prompt, current=None):
    while True:
        value = input(prompt).strip()
        if not value and current is not None:
            return current
        if value.isdigit() and 1 <= int(value) <= 120:
            return int(value)
        print("Please enter a valid age (1-120).")


def print_student(roll, d):
    print(f"Roll: {roll}, Name: {d['Name']}, Age: {d['Age']}, Course: {d['Course']}")


def add_student(students):
    roll = get_nonempty("Enter Roll Number: ")
    if roll in students:
        print("Student already exists!")
        return
    name = get_nonempty("Enter Name: ")
    age = get_age("Enter Age: ")
    course = get_nonempty("Enter Course: ")
    students[roll] = {"Name": name, "Age": age, "Course": course}
    save_students(students)
    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return
    for roll, d in sorted(students.items()):
        print_student(roll, d)


def update_student(students):
    roll = input("Enter Roll Number to update: ").strip()
    if roll not in students:
        print("Student not found.")
        return
    cur = students[roll]
    print("Enter new details (leave blank to keep current value):")
    name = input(f"Name ({cur['Name']}): ").strip() or cur["Name"]
    age = get_age(f"Age ({cur['Age']}): ", current=cur["Age"])
    course = input(f"Course ({cur['Course']}): ").strip() or cur["Course"]
    students[roll] = {"Name": name, "Age": age, "Course": course}
    save_students(students)
    print("Student updated successfully!")


def delete_student(students):
    roll = input("Enter Roll Number to delete: ").strip()
    if roll in students:
        del students[roll]
        save_students(students)
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def search_student(students):
    term = input("Search by name: ").strip().lower()
    matches = {r: d for r, d in students.items() if term in d["Name"].lower()}
    if not matches:
        print("No matching students.")
        return
    for roll, d in matches.items():
        print_student(roll, d)


def menu():
    students = load_students()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": update_student,
        "4": delete_student,
        "5": search_student,
    }
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Search Student")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "6":
            print("Exiting system...")
            break
        action = actions.get(choice)
        if action:
            action(students)
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting system...")

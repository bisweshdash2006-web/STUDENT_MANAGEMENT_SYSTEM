# Student Management System

students = {}

def add_student():
    roll = input("Enter Roll Number: ")
    if roll in students:
        print("Student already exists!")
    else:
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")
        students[roll] = {"Name": name, "Age": age, "Course": course}
        print("Student added successfully!")

def view_students():
    if not students:
        print("No student records found.")
    else:
        for roll, details in students.items():
            print(f"Roll: {roll}, Name: {details['Name']}, Age: {details['Age']}, Course: {details['Course']}")

def update_student():
    roll = input("Enter Roll Number to update: ")
    if roll in students:
        print("Enter new details (leave blank to keep current value):")
        name = input(f"Name ({students[roll]['Name']}): ") or students[roll]['Name']
        age = input(f"Age ({students[roll]['Age']}): ") or students[roll]['Age']
        course = input(f"Course ({students[roll]['Course']}): ") or students[roll]['Course']
        students[roll] = {"Name": name, "Age": age, "Course": course}
        print("Student updated successfully!")
    else:
        print("Student not found.")

def delete_student():
    roll = input("Enter Roll Number to delete: ")
    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found.")

def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting system...")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the system
menu()

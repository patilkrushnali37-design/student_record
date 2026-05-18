# Student Record Management System
# Python CLI Project

import csv
import os

FILE_NAME = "students.csv"


# ---------------------------
# Create file if not exists
# ---------------------------
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Name", "Age", "Marks", "Subject"])


# ---------------------------
# Add Student
# ---------------------------
def add_student():
    name = input("Enter student name: ")
    age = input("Enter age: ")
    marks = input("Enter marks: ")
    subject = input("Enter subject: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, marks, subject])

    print("Student added successfully!\n")


# ---------------------------
# View Students
# ---------------------------
def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        print("\n----- Student Records -----")
        for row in reader:
            print(row)
        print()


# ---------------------------
# Search Student
# ---------------------------
def search_student():
    search_name = input("Enter student name to search: ")

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) > 0 and row[0].lower() == search_name.lower():
                print("\nStudent Found:")
                print(f"Name: {row[0]}")
                print(f"Age: {row[1]}")
                print(f"Marks: {row[2]}")
                print(f"Subject: {row[3]}")
                found = True

    if not found:
        print("Student not found!\n")


# ---------------------------
# Delete Student
# ---------------------------
def delete_student():
    delete_name = input("Enter student name to delete: ")

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0].lower() != delete_name.lower():
                rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print("Student deleted successfully!\n")


# ---------------------------
# Main Menu
# ---------------------------
def menu():
    create_file()

    while True:
        print("===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Try again.\n")


# Run Program
menu()

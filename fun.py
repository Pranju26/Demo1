
import json
import os

class StudentManagementSystem:

    def __init__(self):
        self.students = {}
        self.filename = "students.json"
        self.load_data()

    # Load student records
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    self.students = json.load(file)
            except (json.JSONDecodeError, OSError):
                self.students = {}

    # Save student records
    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    # Add student
    def add_student(self):
        print("\n--- Add New Student ---")

        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")
        email = input("Enter Email: ")

        self.students[student_id] = {
            "name": name,
            "age": age,
            "course": course,
            "email": email,
            "marks": []
        }

        self.save_data()
        print("Student added successfully!")

    # Display all students
    def display_students(self):
        print("\n--- All Students ---")

        if not self.students:
            print("No student records found.")
            return

        for student_id, details in self.students.items():
            print("\nStudent ID:", student_id)
            print("Name:", details["name"])
            print("Age:", details["age"])
            print("Course:", details["course"])
            print("Email:", details["email"])
            print("Marks:", details["marks"])

    # Search student
    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        if student_id in self.students:
            print("\nStudent Found!")
            print(self.students[student_id])
        else:
            print("Student not found!")

    # Update student
    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        if student_id not in self.students:
            print("Student not found!")
            return

        details = self.students[student_id]

        details["name"] = input("Enter New Name: ") or details["name"]
        details["age"] = input("Enter New Age: ") or details["age"]
        details["course"] = input("Enter New Course: ") or details["course"]
        details["email"] = input("Enter New Email: ") or details["email"]

        self.save_data()
        print("Student updated successfully!")

    # Add marks
    def add_marks(self):
        student_id = input("Enter Student ID: ")

        if student_id not in self.students:
            print("Student not found!")
            return

        try:
            marks = float(input("Enter Marks (0-100): "))

            if not 0 <= marks <= 100:
                print("Marks must be between 0 and 100.")
                return

            self.students[student_id]["marks"].append(marks)
            self.save_data()
            print("Marks added successfully!")

        except ValueError:
            print("Please enter valid marks.")

    # Calculate average
    def calculate_result(self):
        student_id = input("Enter Student ID: ")

        if student_id not in self.students:
            print("Student not found!")
            return

        marks = self.students[student_id]["marks"]

        if not marks:
            print("No marks available.")
            return

        average = sum(marks) / len(marks)

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "Fail"

        print("\n--- Student Result ---")
        print("Name:", self.students[student_id]["name"])
        print("Total Marks:", sum(marks))
        print("Average:", round(average, 2))
        print("Grade:", grade)

    # Delete student
    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        if student_id in self.students:
            del self.students[student_id]
            self.save_data()
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # Main menu
    def menu(self):
        while True:
            print("\n================================")
            print("   STUDENT MANAGEMENT SYSTEM")
            print("================================")
            print("1. Add Student")
            print("2. Display All Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Add Marks")
            print("6. Calculate Result")
            print("7. Delete Student")
            print("8. Exit")
            print("================================")

            choice = input("Enter Your Choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.display_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.add_marks()
            elif choice == "6":
                self.calculate_result()
            elif choice == "7":
                self.delete_student()
            elif choice == "8":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice! Try again.")


# Run application
if __name__ == "__main__":
    system = StudentManagementSystem()
    system.menu()
uifdrjyfk
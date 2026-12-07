diplay student details using encapsulation make a menu driven program to add and display student

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.students_list = []

    def add_student(self, name, roll_no, marks):
        if self.find_student(roll_no) is not None:
            print(f"Student with Roll Number {roll_no} already exists.")
            return False
        student = Student(name, roll_no, marks)
        self.students_list.append(student)
        print("Student added successfully.")
        return True

    def display_students(self):
        if not self.students_list:
            print("No student records found.")
            return
        for student in self.students_list:
            student.display()

    def find_student(self, roll_no):
        for student in self.students_list:
            if student.roll_no == roll_no:
                return student
        return None

    def delete_student(self, roll_no):
        student = self.find_student(roll_no)
        if student is None:
            print(f"Student with Roll Number {roll_no} not found.")
            return False
        self.students_list.remove(student)
        print(f"Student with Roll Number {roll_no} deleted.")
        return True


def main():
    system = StudentManagementSystem()
    # Pre-populating with your sample data
    system.add_student("sid", 1, 85)
    system.add_student("dom", 2, 30)

    while True:
        print("\n--- Student Management Menu ---")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Display All Students")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter Name: ").strip()
            roll_no = int(input("Enter Roll Number: "))
            marks = float(input("Enter Marks: "))
            system.add_student(name, roll_no, marks)

        elif choice == "2":
            roll_no = int(input("Enter Roll Number to search: "))
            found_student = system.find_student(roll_no)
            if found_student:
                print("\nStudent Found:")
                found_student.display()
            else:
                print("Student not found.")

        elif choice == "3":
            print("\nAll Students:")
            system.display_students()

        elif choice == "4":
            roll_no = int(input("Enter Roll Number to delete: "))
            system.delete_student(roll_no)

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

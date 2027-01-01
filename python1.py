
students = []

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")

        marks = []
        for i in range(1, 4):
            mark = float(input(f"Enter subject {i} marks: "))
            marks.append(mark)

        total = sum(marks)
        average = total / 3

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "Fail"

        student = {
            "name": name,
            "roll": roll,
            "marks": marks,
            "total": total,
            "average": average,
            "grade": grade
        }

        students.append(student)

        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            for s in students:
                print("\nName:", s["name"])
                print("Roll Number:", s["roll"])
                print("Marks:", s["marks"])
                print("Total:", s["total"])
                print("Average:", round(s["average"], 2))
                print("Grade:", s["grade"])

    elif choice == "3":
        roll = input("Enter roll number to search: ")

        found = False

        for s in students:
            if s["roll"] == roll:
                print("Student Name:", s["name"])
                print("Marks:", s["marks"])
                print("Grade:", s["grade"])
                found = True
                break

        if not found:
            print("Student not found!")

    elif choice == "4":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Try again.")

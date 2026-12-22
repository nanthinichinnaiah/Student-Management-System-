students = []
attendance_records = {}

def add_student():
    name = input("Enter student name: ")
    students.append(name)
    attendance_records[name] = []
    print("Student added successfully!")

def mark_attendance():
    name = input("Enter student name: ")
    if name in students:
        status = input("Enter P for Present or A for Absent: ").upper()
        if status == "P":
            attendance_records[name].append("Present")
            print(name, "- Present")
        elif status == "A":
            attendance_records[name].append("Absent")
            print(name, "- Absent")
        else:
            print("Invalid status")
    else:
        print("Student not found!")

def view_attendance():
    print("\n--- Attendance Records ---")
    for name, records in attendance_records.items():
        print(name, ":", records)

while True:
    print("\n1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        view_attendance()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Invalid choice!")
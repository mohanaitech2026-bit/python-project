students = {}

while True:
    print("\n--- Educational System ---")
    print("1. Add student details")
    print("2. Display student details")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == '1':
        name = input("Enter student name: ").strip()
        roll_no = input("Enter roll number: ").strip()
        grade = input("Enter grade/class: ").strip()

        student = {
            "name": name,
            "roll_no": roll_no,
            "grade": grade
        }
        students[name]=student
        students[roll_no]=student
        students[grade]=student
        print("Student details added successfully!")

    elif choice == '2':
        if not students:
            print("No student records found.")
        else:
            print("\n--- Student Records ---")
            for i in students:
              for key,value in student.items():
                print(key,":",value)

    elif choice == '3':
        print("Exiting Educational System...")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 3.")

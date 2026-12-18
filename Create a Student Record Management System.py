while True:
    print("\n1. Add student")
    print("2. Display students")
    print("3. Search student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")

        with open("students.txt", "a") as file:
            file.write(name + "," + roll + "," + marks + "\n")

        print("Student added successfully")

    elif choice == "2":
        try:
            with open("students.txt", "r") as file:
                for line in file:
                    name, roll, marks = line.strip().split(",")

                    print("\nName:", name)
                    print("Roll number:", roll)
                    print("Marks:", marks)

        except FileNotFoundError:
            print("No student records found")

    elif choice == "3":
        search = input("Enter roll number: ")
        found = False

        try:
            with open("students.txt", "r") as file:
                for line in file:
                    name, roll, marks = line.strip().split(",")

                    if roll == search:
                        print("Name:", name)
                        print("Roll number:", roll)
                        print("Marks:", marks)
                        found = True
                        break

            if not found:
                print("Student not found")

        except FileNotFoundError:
            print("No student records found")

    elif choice == "4":
        print("Thank you")
        break

    else:
        print("Invalid choice")

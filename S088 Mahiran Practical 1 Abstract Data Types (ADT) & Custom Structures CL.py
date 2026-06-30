students = []

while True:
    print("\n===== Student ADT System =====")
    print("1. Create")
    print("2. Update")
    print("3. Delete")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        students.append([roll, name])
        print("Student Added Successfully!")

    elif choice == "2":
        roll = input("Enter Roll No to Update: ")
        found = False
        for s in students:
            if s[0] == roll:
                s[1] = input("Enter New Name: ")
                print("Student Updated Successfully!")
                found = True
                break
        if not found:
            print("Student Not Found!")

    elif choice == "3":
        roll = input("Enter Roll No to Delete: ")
        found = False
        for s in students:
            if s[0] == roll:
                students.remove(s)
                print("Student Deleted Successfully!")
                found = True
                break
        if not found:
            print("Student Not Found!")

    elif choice == "4":
        if len(students) == 0:
            print("No Student Records.")
        else:
            print("\nStudent List")
            for s in students:
                print("Roll:", s[0], " Name:", s[1])

    elif choice == "5":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")

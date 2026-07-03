import os

FILE = "students.txt"


# Add Student
def add_student():
    sid = input("Enter Student ID: ")

   
    if os.path.exists(FILE):
        f = open(FILE, "r")
        for line in f:
            record = line.strip().split(",")
            if record[0] == sid:
                print("Student ID already exists!")
                f.close()
                return
        f.close()

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    branch = input("Enter Branch: ")

    f = open(FILE, "a")
    f.write(sid + "," + name + "," + str(age) + "," + branch + "\n")
    f.close()

    print("✅Student Added Successfully!\n")

# View Students
def view_students():
    if not os.path.exists(FILE):
        print("No Records Found!\n")
        return

    f = open(FILE, "r")
    data = f.readlines()
    f.close()

    if len(data) == 0:
        print("No Records Found!\n")
    else:
        print("\n------ Student Records ------")
        for line in data:
            print(line.strip())
        print()


# Search Student
def search_student():
    sid = input("Enter Student ID to Search: ")

    f = open(FILE, "r")
    found = False

    for line in f:
        record = line.strip().split(",")

        if record[0] == sid:
            print("\nStudent Found")
            print("ID:", record[0])
            print("Name:", record[1])
            print("Age:", record[2])
            print("Branch:", record[3])
            found = True
            break

    f.close()

    if not found:
        print("Student Not Found!\n")


# Update Student
def update_student():
    sid = input("Enter Student ID to Update: ")

    f = open(FILE, "r")
    data = f.readlines()
    f.close()

    f = open(FILE, "w")
    found = False

    for line in data:
        record = line.strip().split(",")

        if record[0] == sid:
            print("Enter New Details")

            name = input("Name: ")
            age = int(input("Age: "))
            branch = input("Branch: ")

            f.write(sid + "," + name + "," + str(age) + "," + branch + "\n")
            found = True

        else:
            f.write(line)

    f.close()

    if found:
        print("Record Updated Successfully!\n")
    else:
        print("Student Not Found!\n")


# Delete Student
def delete_student():
    sid = input("Enter Student ID to Delete: ")

    f = open(FILE, "r")
    data = f.readlines()
    f.close()

    f = open(FILE, "w")
    found = False

    for line in data:
        record = line.strip().split(",")

        if record[0] == sid:
            found = True
        else:
            f.write(line)

    f.close()

    if found:
        print("Record Deleted Successfully!\n")
    else:
        print("Student Not Found!\n")


# Main Menu
while True:

    print("========== Student Record Management ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!\n")

# Menu Driven Program for Student Record Management using File Handling

import os
import pickle

FILENAME = "student_records.dat"

# Function to add student record
def add_record():
    file = open(FILENAME, "ab")

    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    record = [roll, name, marks]

    pickle.dump(record, file)
    file.close()

    print("Record Added Successfully!\n")


# Function to display all records
def display_records():
    if not os.path.exists(FILENAME):
        print("No records found!\n")
        return

    file = open(FILENAME, "rb")

    print("\n--- Student Records ---")

    try:
        while True:
            record = pickle.load(file)
            print("Roll No:", record[0])
            print("Name    :", record[1])
            print("Marks   :", record[2])
            print("----------------------")
    except EOFError:
        file.close()


# Function to search a student record
def search_record():
    if not os.path.exists(FILENAME):
        print("No records found!\n")
        return

    roll = int(input("Enter Roll Number to Search: "))

    file = open(FILENAME, "rb")
    found = False

    try:
        while True:
            record = pickle.load(file)

            if record[0] == roll:
                print("\nRecord Found!")
                print("Roll No:", record[0])
                print("Name    :", record[1])
                print("Marks   :", record[2])
                found = True
                break

    except EOFError:
        if not found:
            print("Record Not Found!")

    file.close()


# Function to delete a record
def delete_record():
    if not os.path.exists(FILENAME):
        print("No records found!\n")
        return

    roll = int(input("Enter Roll Number to Delete: "))

    file = open(FILENAME, "rb")
    temp = open("temp.dat", "wb")

    found = False

    try:
        while True:
            record = pickle.load(file)

            if record[0] != roll:
                pickle.dump(record, temp)
            else:
                found = True

    except EOFError:
        pass

    file.close()
    temp.close()

    os.remove(FILENAME)
    os.rename("temp.dat", FILENAME)

    if found:
        print("Record Deleted Successfully!\n")
    else:
        print("Record Not Found!\n")


# Function to modify a record
def modify_record():
    if not os.path.exists(FILENAME):
        print("No records found!\n")
        return

    roll = int(input("Enter Roll Number to Modify: "))

    file = open(FILENAME, "rb")
    temp = open("temp.dat", "wb")

    found = False

    try:
        while True:
            record = pickle.load(file)

            if record[0] == roll:
                print("Enter New Details")

                name = input("Enter New Name: ")
                marks = float(input("Enter New Marks: "))

                new_record = [roll, name, marks]
                pickle.dump(new_record, temp)

                found = True
            else:
                pickle.dump(record, temp)

    except EOFError:
        pass

    file.close()
    temp.close()

    os.remove(FILENAME)
    os.rename("temp.dat", FILENAME)

    if found:
        print("Record Modified Successfully!\n")
    else:
        print("Record Not Found!\n")


# Main Menu
while True:
    print("\n===== STUDENT RECORD MENU =====")
    print("1. Add Record")
    print("2. Display Records")
    print("3. Search Record")
    print("4. Delete Record")
    print("5. Modify Record")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_record()

    elif choice == 2:
        display_records()

    elif choice == 3:
        search_record()

    elif choice == 4:
        delete_record()

    elif choice == 5:
        modify_record()

    elif choice == 6:
        print("Program Exited")
        break

    else:
        print("Invalid Choice! Please Try Again.")

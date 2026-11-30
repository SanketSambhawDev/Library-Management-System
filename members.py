import csv
import os


def generate_member_id():

    if not os.path.exists("members.csv"):
        return "M101"

    with open("members.csv", "r", newline="") as file:
        data = csv.reader(file)

        next(data, None)

        ids = []

        for row in data:
            if row:
                number = int(row[0][1:])
                ids.append(number)

        if not ids:
            return "M101"

        new_id = max(ids) + 1

        return "M" + str(new_id)


def register_member():

    name = input("Enter member name: ")
    email = input("Enter email address: ")
    phone = input("Enter phone number: ")

    file_exists = os.path.exists("members.csv")

    members = []

    if file_exists:
        with open("members.csv", "r", newline="") as file:
            data = csv.reader(file)
            next(data, None)

            for row in data:
                if row:
                    members.append(row)

    for row in members:
        if row[2].lower() == email.lower():
            print("This email is already registered!")
            return

        if row[3] == phone:
            print("This phone number is already registered!")
            return

    member_id = generate_member_id()

    with open("members.csv", "a", newline="") as file:
        data = csv.writer(file)

        if not file_exists:
            data.writerow(["Member_ID", "Name", "Email", "Phone"])

        data.writerow([member_id, name, email, phone])

    print("Member registered successfully!")
    print("Member ID:", member_id)  



def view_members():

    if not os.path.exists("members.csv"):
        print("No members registered yet.")
        return

    with open("members.csv", "r", newline="") as file:
        data = csv.reader(file)

        next(data, None)

        print("\n========== LIBRARY MEMBER RECORDS ==========")
        print(f"{'Member ID':<12}{'Name':<20}{'Email':<30}{'Phone'}")
        print("-" * 80)

        found = False

        for row in data:
            if row:
                print(f"{row[0]:<12}{row[1]:<20}{row[2]:<30}{row[3]}")
                found = True

        if not found:
            print("No members have been registered yet.")
